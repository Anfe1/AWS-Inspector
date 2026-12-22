import boto3
from botocore.exceptions import ClientError

from src.inspectors import ACTIVE_AUDIT_LOG
from src.inspectors.s3.s3_inspector import check_bucket_policy_status, check_bucket_acl, check_bucket_bpa_configuration, check_bucket_encryption, check_bucket_logging

def run_audit():

    print("\nInitiating AWS resource inspection")

    #TODO: Run the application logic that audits the AWS services
    #TODO: Need to reformat for better calling of inspector functions, at the moment the app only calls in s3 inspections
    # it might be best to reformat to include a set of inspector functions to keep the main file cleaner.
    #TODO: Containerize the app
    #TODO: CI/CD

    try:
        # Initialize s3 client
        print("\nInitiating S3 inspection")
        s3_client = boto3.client("s3")
        response = s3_client.list_buckets()
        buckets = response.get('Buckets', [])

        if not buckets:
            print("No buckets found.")
            return

        #TODO: Call in inspector functions
        for bucket in buckets:

            bucket_name = bucket['Name']

            policy_status_results = check_bucket_policy_status(s3_client, bucket_name)
            acl_status_results = check_bucket_acl(s3_client, bucket_name)
            check_bpa_config_results = check_bucket_bpa_configuration(s3_client, bucket_name)
            check_bucket_encryption_results = check_bucket_encryption(s3_client, bucket_name)
            check_bucket_logging_results = check_bucket_logging(s3_client, bucket_name)



    except ClientError as e:
        print(f"Error listing buckets: {e}")
        return

    if not buckets:
        print("No S3 buckets found.")
        return


    # Results logs
    ACTIVE_AUDIT_LOG.extend([policy_status_results, acl_status_results, check_bpa_config_results, check_bucket_encryption_results, check_bucket_logging_results])

    #TODO: Create a detailed report

    #Logging
    for log in ACTIVE_AUDIT_LOG:
        print(f"[{log}]")

if __name__ == "__main__":
    run_audit()