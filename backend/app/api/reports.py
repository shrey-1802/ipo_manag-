from flask import Blueprint, request, jsonify, Response
from ..models import IPO
from ..services.reports import build_research_report, render_report_markdown

reports_bp = Blueprint("reports", __name__)


@reports_bp.get("/<int:ipo_id>")
def get_report(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    report = build_research_report(ipo)
    fmt = request.args.get("format", "json").lower()
    if fmt in ("md", "markdown"):
        return Response(
            render_report_markdown(report),
            mimetype="text/markdown",
            headers={"Content-Disposition": f'attachment; filename="ipo_report_{ipo.id}.md"'},
        )
    return jsonify(report)


@reports_bp.post("/documents/parse")
def parse_document():
    """Extract text preview from an uploaded RHP/DRHP PDF using PyMuPDF if available."""
    if "file" not in request.files:
        return jsonify({"error": "No PDF file uploaded (expected form field 'file')."}), 422

    uploaded = request.files["file"]
    if not uploaded.filename or not uploaded.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are supported."}), 422

    raw_bytes = uploaded.read()
    try:
        import fitz  # PyMuPDF

        doc = fitz.open(stream=raw_bytes, filetype="pdf")
        pages = len(doc)
        preview = "\n".join(doc[i].get_text() for i in range(min(3, pages)))
        return jsonify({"filename": uploaded.filename, "pages": pages, "parser": "pymupdf", "preview": preview[:4000]})
    except ImportError:
        return jsonify(
            {
                "filename": uploaded.filename,
                "size_bytes": len(raw_bytes),
                "parser": "unavailable",
                "message": "Install PyMuPDF (pymupdf) in the backend environment to enable PDF text extraction.",
            }
        ), 501
