import boto3
import sys
import os

def upload_file(bucket_name, file_path):
    s3 = boto3.client('s3')

    if not os.path.exists(file_path):
        print("❌ File not found")
        return

    file_name = os.path.basename(file_path)

    try:
        s3.upload_file(file_path, bucket_name, file_name)
        print("✅ File uploaded successfully")

        # List objects
        print("\nFiles in bucket:")
        response = s3.list_objects_v2(Bucket=bucket_name)

        if 'Contents' in response:
            for obj in response['Contents']:
                print("-", obj['Key'])
        else:
            print("Bucket empty")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python upload_s3.py <bucket> <file>")
    else:
        upload_file(sys.argv[1], sys.argv[2])
