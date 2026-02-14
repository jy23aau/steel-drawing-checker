"""
Steel Drawing Checker - Streamlit Web Application

A lovable, user-friendly tool for checking Tekla steel drawing PDFs.
Verifies piecemarks, dates, and dimensions across multiple drawing categories.
"""

import streamlit as st
import pandas as pd
import io
import tempfile
import os
from datetime import datetime
import traceback

import config
from utils.file_utils import (
    extract_file_pairs,
    validate_pdf_uploads,
    format_file_list,
)
from core.piecemark_extractor import build_piecemark_index
from core.checks import (
    analyze_drawing_file,
    compare_piecemarks,
    build_drawing_status_report,
    generate_summary_stats,
)

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title=config.APP_TITLE,
    layout=config.APP_LAYOUT,
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 0.5em;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .subheader {
        font-size: 1.3em;
        font-weight: bold;
        margin-top: 1em;
        margin-bottom: 0.5em;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 0.75rem;
        border-radius: 0.25rem;
        margin: 0.5em 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
        padding: 0.75rem;
        border-radius: 0.25rem;
        margin: 0.5em 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 0.75rem;
        border-radius: 0.25rem;
        margin: 0.5em 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================================
# INITIALIZE SESSION STATE
# ============================================================================
if "run_completed" not in st.session_state:
    st.session_state.run_completed = False
if "comparison_df" not in st.session_state:
    st.session_state.comparison_df = None
if "status_df" not in st.session_state:
    st.session_state.status_df = None
if "summary_stats" not in st.session_state:
    st.session_state.summary_stats = None


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================
def convert_df_to_csv(df: pd.DataFrame) -> str:
    """Convert DataFrame to CSV string."""
    return df.to_csv(index=False)


def convert_df_to_excel(df: pd.DataFrame) -> bytes:
    """Convert DataFrame to Excel bytes."""
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df.to_excel(writer, index=False)
    buffer.seek(0)
    return buffer.getvalue()


def get_match_explanation(match_option: str) -> str:
    """Get user-friendly explanation for match option."""
    explanations = {
        "Assembly vs GA": "Check that all assembly piecemarks appear on GA (General Assembly) drawings.",
        "Assembly vs Single-part": "Verify that all assembly marks are documented in individual single-part drawings.",
        "Assembly vs Design": "Ensure all assembly pieces are covered in the design drawings.",
        "GA vs Design": "Compare General Assembly marks with Design drawing documentation.",
        "Single-part vs Design": "Verify single-part marks match the design documentation.",
    }
    return explanations.get(match_option, "")


# ============================================================================
# MAIN APP
# ============================================================================

st.markdown(
    '<div class="main-header">🏗️ Steel Drawing Checker</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    Welcome! Upload your Tekla drawing PDFs and let this assistant help you catch missing 
    marks, dates, and dimensions before issuance. 
    
    **Quick start:**
    1. Upload your drawings in separate groups
    2. Choose what to match
    3. Click "Run Checks"
    4. Review results and download reports
    """
)

st.divider()

# ============================================================================
# SECTION 1: UPLOAD DRAWINGS
# ============================================================================
st.markdown('<div class="subheader">📄 Step 1: Upload Drawings</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Assembly / Detail Drawings**")
    assembly_uploads = st.file_uploader(
        "Upload assembly/detail PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        key="assembly_uploader",
    )
    is_valid, msg = validate_pdf_uploads(assembly_uploads)
    if not is_valid:
        st.error(msg)

with col2:
    st.markdown("**Single-Part Drawings**")
    single_part_uploads = st.file_uploader(
        "Upload single-part PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        key="single_part_uploader",
    )
    is_valid, msg = validate_pdf_uploads(single_part_uploads)
    if not is_valid:
        st.error(msg)

col3, col4 = st.columns(2)

with col3:
    st.markdown("**GA Drawings**")
    ga_uploads = st.file_uploader(
        "Upload GA (General Assembly) PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        key="ga_uploader",
    )
    is_valid, msg = validate_pdf_uploads(ga_uploads)
    if not is_valid:
        st.error(msg)

with col4:
    st.markdown("**Design Drawings**")
    design_uploads = st.file_uploader(
        "Upload design PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        key="design_uploader",
    )
    is_valid, msg = validate_pdf_uploads(design_uploads)
    if not is_valid:
        st.error(msg)

# Show upload summary
st.markdown("**Upload Summary:**")
col_a, col_b, col_c, col_d = st.columns(4)
with col_a:
    st.metric("Assembly", len(assembly_uploads))
with col_b:
    st.metric("Single-part", len(single_part_uploads))
with col_c:
    st.metric("GA", len(ga_uploads))
with col_d:
    st.metric("Design", len(design_uploads))

st.divider()

# ============================================================================
# SECTION 2: MATCH SELECTION
# ============================================================================
st.markdown('<div class="subheader">🔍 Step 2: Choose What to Match</div>', unsafe_allow_html=True)

match_option = st.radio(
    "Select comparison option:",
    options=config.MATCH_OPTIONS,
    horizontal=False,
)

st.info(f"💡 {get_match_explanation(match_option)}")

st.divider()

# ============================================================================
# SECTION 3: RUN CHECKS
# ============================================================================
st.markdown('<div class="subheader">⚙️ Step 3: Run Checks</div>', unsafe_allow_html=True)

# Validation before running checks
def validate_inputs():
    """Validate that required files are uploaded."""
    source_cat, target_cat = config.MATCH_MAPPING[match_option]
    
    upload_map = {
        "assembly": assembly_uploads,
        "single_part": single_part_uploads,
        "ga": ga_uploads,
        "design": design_uploads,
    }
    
    if not upload_map[source_cat]:
        st.error(f"❌ {source_cat.replace('_', ' ').title()} drawings required for this comparison.")
        return False
    
    if not upload_map[target_cat]:
        st.error(f"❌ {target_cat.replace('_', ' ').title()} drawings required for this comparison.")
        return False
    
    return True


if st.button("▶️ Run Checks", type="primary", use_container_width=True):
    if not validate_inputs():
        st.stop()
    
    st.session_state.run_completed = False
    
    with st.spinner("🔄 Processing drawings... This may take a moment."):
        try:
            import tempfile
            import os
            # Map match option to categories
            source_cat, target_cat = config.MATCH_MAPPING[match_option]
            
            # Prepare file data
            upload_map = {
                "assembly": assembly_uploads,
                "single_part": single_part_uploads,
                "ga": ga_uploads,
                "design": design_uploads,
            }
            
            # Extract source and target files
            source_uploads = upload_map[source_cat]
            target_uploads = upload_map[target_cat]
            
            source_bytes, source_names = extract_file_pairs(source_uploads)
            target_bytes, target_names = extract_file_pairs(target_uploads)
            
            # Analyze all drawings
            all_analyses = {}
            
            # Analyze source drawings
            source_analyses = []
            for file_bytes, file_name in zip(source_bytes, source_names):
                analysis = analyze_drawing_file(file_bytes, file_name)
                source_analyses.append(analysis)
            all_analyses[source_cat] = source_analyses
            
            # Analyze target drawings
            target_analyses = []
            for file_bytes, file_name in zip(target_bytes, target_names):
                analysis = analyze_drawing_file(file_bytes, file_name)
                target_analyses.append(analysis)
            all_analyses[target_cat] = target_analyses
            
            # Analyze other categories if they have uploads
            for cat, uploads in upload_map.items():
                if cat not in [source_cat, target_cat] and uploads:
                    cat_bytes, cat_names = extract_file_pairs(uploads)
                    cat_analyses = []
                    for file_bytes, file_name in zip(cat_bytes, cat_names):
                        analysis = analyze_drawing_file(file_bytes, file_name)
                        cat_analyses.append(analysis)
                    all_analyses[cat] = cat_analyses
            
            # Build piecemark indexes
            source_index = build_piecemark_index(source_bytes, source_names)
            target_index = build_piecemark_index(target_bytes, target_names)
            
            # Compare piecemarks
            comparison_df = compare_piecemarks(source_index, target_index)
            
            # Build status report
            status_df = build_drawing_status_report(all_analyses)
            
            # Generate summary stats
            summary_stats = generate_summary_stats(comparison_df, status_df)
            
            # Save to session state
            st.session_state.comparison_df = comparison_df
            st.session_state.status_df = status_df
            st.session_state.summary_stats = summary_stats
            st.session_state.run_completed = True
            
            st.success("✅ Checks completed successfully!")
            
        except Exception as e:
            st.error(f"❌ Error during processing: {str(e)}")
            st.exception(e)

st.divider()

# ============================================================================
# SECTION 4: RESULTS
# ============================================================================
if st.session_state.run_completed and st.session_state.comparison_df is not None:
    st.markdown('<div class="subheader">📊 Step 4: Results</div>', unsafe_allow_html=True)
    
    # Summary statistics
    stats = st.session_state.summary_stats
    
    col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
    with col_stat1:
        st.metric(
            "Missing Piecemarks",
            stats["missing_in_target"],
            f"of {stats['total_piecemarks']} total",
        )
    with col_stat2:
        st.metric(
            "Missing Dates",
            stats["missing_date"],
            f"of {stats['total_drawings']} drawings",
        )
    with col_stat3:
        st.metric(
            "Missing Dimensions",
            stats["missing_dimensions"],
            f"of {stats['total_drawings']} drawings",
        )
    with col_stat4:
        st.metric(
            "Total Drawings",
            stats["total_drawings"],
        )
    
    st.markdown("---")
    
    # UK Steel Detailing Standards Compliance
    st.markdown("**🇬🇧 UK Steel Detailing Standards Compliance**")
    
    status_df = st.session_state.status_df
    if not status_df.empty:
        # Show compliance metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            date_compliance = (status_df["Date_OK"] == "✓").sum()
            st.metric("Date Present", f"{date_compliance}/{len(status_df)}")
        
        with col2:
            dim_compliance = (status_df["Dimensions_OK"] == "✓").sum()
            st.metric("Dimensions Present", f"{dim_compliance}/{len(status_df)}")
        
        with col3:
            title_compliance = (status_df["Title_Complete"] == "✓").sum()
            st.metric("Title Block Complete", f"{title_compliance}/{len(status_df)}")
        
        with col4:
            fastener_count = (status_df["Has_Fasteners"] == "✓").sum()
            st.metric("Fastener Details", f"{fastener_count}/{len(status_df)}")
    
    st.markdown("---")
    
    # Piecemark Comparison
    st.markdown("**Piecemark Comparison**")
    
    comparison_df = st.session_state.comparison_df
    
    # Add color coding for visibility
    def highlight_missing(row):
        if not row["Found_in_target"]:
            return ["background-color: #ffcccc"] * len(row)
        else:
            return ["background-color: #ccffcc"] * len(row)
    
    styled_comparison = comparison_df.style.apply(
        highlight_missing,
        axis=1,
        subset=None,
    )
    
    st.dataframe(styled_comparison, use_container_width=True)
    
    col_dl1, col_dl2 = st.columns(2)
    with col_dl1:
        csv_comparison = convert_df_to_csv(comparison_df)
        st.download_button(
            label="📥 Download Comparison as CSV",
            data=csv_comparison,
            file_name=f"piecemark_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
        )
    
    with col_dl2:
        excel_comparison = convert_df_to_excel(comparison_df)
        st.download_button(
            label="📥 Download Comparison as Excel",
            data=excel_comparison,
            file_name=f"piecemark_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    
    st.markdown("---")
    
    # Drawing Status with UK Standards
    st.markdown("**📋 Per-Drawing Status (UK Steel Detailing Standards)**")
    
    status_df = st.session_state.status_df
    st.dataframe(status_df, use_container_width=True)
    
    col_dl3, col_dl4 = st.columns(2)
    with col_dl3:
        csv_status = convert_df_to_csv(status_df)
        st.download_button(
            label="📥 Download Status as CSV",
            data=csv_status,
            file_name=f"drawing_status_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
        )
    
    with col_dl4:
        excel_status = convert_df_to_excel(status_df)
        st.download_button(
            label="📥 Download Status as Excel",
            data=excel_status,
            file_name=f"drawing_status_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

else:
    if not st.session_state.run_completed:
        st.info("📋 Results will appear here after you run the checks.")

# ============================================================================
# FOOTER
# ============================================================================
st.divider()
st.markdown(
    """
    ---
    **Steel Drawing Checker** | Built with ❤️ for Tekla professionals
    
    Have feedback or found a bug? Adjust configuration in `config.py` and run again.
    """
)
