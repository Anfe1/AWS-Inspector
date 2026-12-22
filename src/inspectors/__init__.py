# Metadata version
__version__ = "1.0.0"

from .s3 import check_bucket_policy_status, check_bucket_acl, check_bucket_bpa_configuration, check_bucket_encryption, check_bucket_logging

print(f"Initializing AWS Compliance Engine v{__version__}...")
ACTIVE_AUDIT_LOG = []