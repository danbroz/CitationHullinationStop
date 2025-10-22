"""
Citation Hullination Stop Library

A Python library for filtering academic references to match only in-text citations,
eliminating hallucinated or non-cited references.

Usage:
    from citation_hullination_stop import CitationHullinationStop
    
    cleaner = CitationHullinationStop()
    filtered_refs = cleaner.clean_references(text_content, all_references)
"""

from .cleaner import CitationHullinationStop
from .utils import normalize_token, validate_apa_author

__version__ = "1.0.0"
__author__ = "Citation Hullination Stop Team"
__email__ = "citation.hullination.stop@example.com"

__all__ = [
    "CitationHullinationStop",
    "normalize_token", 
    "validate_apa_author"
]
