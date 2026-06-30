# AWS S3 File Upload Assignment

## 🚀 Objective

Upload a file to AWS S3 using Python (boto3).

## 📂 Files

| File | Description |
|------|-------------|
| `s3.py` | Python script to upload files to S3 |
| `sample.txt` | Test file used for upload |
| `screenshot.png` | Proof of successful upload |

## 🛠️ Prerequisites

- Python 3.x
- AWS account with an S3 bucket
- AWS credentials configured (via `aws configure` or environment variables)

### Install dependencies

```bash
pip install boto3
```

## ⚙️ AWS Configuration

Configure your AWS credentials before running the script:

```bash
aws configure
```

You will be prompted for:
- AWS Access Key ID
- AWS Secret Access Key
- Default region (e.g., `us-east-1`)
- Output format (e.g., `json`)

## ▶️ Usage

```bash
python s3.py <bucket-name> <file-path>
```

**Example:**

```bash
python s3.py my-s3-bucket sample.txt
```

## 📋 How It Works

1. The script takes a bucket name and file path as command-line arguments.
2. It checks whether the specified file exists locally.
3. It uploads the file to the given S3 bucket using `boto3`.
4. After a successful upload, it lists all objects currently in the bucket.

## 🖼️ Screenshot

![Upload Proof](screenshot.png)
