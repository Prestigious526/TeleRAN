"""
Security layer - sanitizes queries and responses to prevent PII leakage.
"""
import re
import hashlib
import time


class TelecomSecurityLayer:
    """Ensures no sensitive network data leaks in queries or responses."""

    SENSITIVE_PATTERNS = [
        (r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', "IP_ADDRESS"),
        (r'password[=:]\s*\S+', "PASSWORD"),
        (r'imsi[=:]\s*\d{15}', "IMSI"),
        (r'imei[=:]\s*\d{15}', "IMEI"),
        (r'[A-Fa-f0-9]{32,}', "POTENTIAL_KEY"),
        (r'bearer\s+[A-Za-z0-9\-._~+/]+=*', "AUTH_TOKEN"),
    ]

    def sanitize_query(self, query):
        """Remove sensitive info from user queries."""
        sanitized = query
        redactions = []
        for pattern, label in self.SENSITIVE_PATTERNS:
            matches = re.findall(pattern, sanitized, re.IGNORECASE)
            if matches:
                redactions.append(label)
                sanitized = re.sub(pattern, f'[REDACTED_{label}]', sanitized, flags=re.IGNORECASE)
        return sanitized, redactions

    def sanitize_response(self, response):
        """Ensure response doesn't contain sensitive data."""
        sanitized = response
        for pattern, label in self.SENSITIVE_PATTERNS:
            sanitized = re.sub(pattern, f'[REDACTED]', sanitized, flags=re.IGNORECASE)
        return sanitized

    def audit_log(self, query, intent, latency_ms):
        """Log query metadata without storing raw queries."""
        return {
            "query_hash": hashlib.sha256(query.encode()).hexdigest()[:16],
            "intent": intent,
            "latency_ms": round(latency_ms, 1),
            "timestamp": time.time(),
        }
