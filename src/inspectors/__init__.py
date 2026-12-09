# Metadata version
__version__ = "1.0.0"

from .s3 import check_bucket_policy_status, check_bucket_acl

print(f"Initializing AWS Compliance Engine v{__version__}...")
ACTIVE_AUDIT_LOG = []