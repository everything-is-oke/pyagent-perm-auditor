"""File permission auditor that detects overly permissive files, SUID binaries, and sensitive data exposure risks"""

from .core import PermAuditor

__all__ = ["PermAuditor"]
__version__ = "1.0.0"
