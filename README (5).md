# AWS File Upload and Email Alert Application

## Project Summary

This project demonstrates a cloud-based file upload application built with AWS services. Users upload files through a web interface hosted on an EC2 instance. Files are stored in Amazon S3, and an email alert can be sent when a new object is created, provided the event notification is configured.

## Key Features

- Web-based file upload interface
- Flask application hosted on Amazon EC2
- File storage using Amazon S3
- S3 object-created event notifications
- Email notifications through Amazon SNS
- AWS infrastructure managed with CloudFormation

## Architecture

```text
User
  |
  v
EC2 Instance (Flask Web Application)
  |
  v
Amazon S3 Bucket
  |
  v
S3 Object-Created Event
  |
  v
Amazon SNS Topic
  |
  v
Email Subscriber
```

> This is the intended event flow. Update it if your deployed stack uses a different arrangement. Include Lambda only if it is actually configured and used.

## AWS Services

| Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Flask application |
| Amazon S3 | Stores uploaded files |
| Amazon SNS | Sends email notifications |
| AWS CloudFormation | Creates and manages AWS resources |
| AWS IAM | Controls permissions |

## Repository Layout

```text
project/
├── ec2/
│   ├── app.py
│   └── templates/
│       └── index.html
├── lambda/
│   └── notification_formatter.py
├── docs/
│   └── screenshots/
└── README.md
```

Adjust this layout to match the files in your repository.

## Screenshots

Add screenshots from your own deployment in `docs/screenshots/`.

### Application Home Page
![Application home page](docs/screenshots/01-application-home.png)

### File Selected
![File selected](docs/screenshots/02-file-selected.png)

### Upload Result
![Upload result](docs/screenshots/03-upload-success.png)

### Uploaded File in S3
![S3 object](docs/screenshots/04-s3-bucket-objects.png)

### S3 Event Notification
![S3 event notification](docs/screenshots/05-s3-event-notification.png)

### Lambda Configuration (if used)
![Lambda configuration](docs/screenshots/06-lambda-function.png)

### SNS Subscription
![SNS subscription](docs/screenshots/07-sns-subscription.png)

### Email Alert
![Email alert](docs/screenshots/08-email-notification.png)

### CloudFormation Stack
![CloudFormation stack](docs/screenshots/09-cloudformation-stack.png)

## Setup Instructions

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_FOLDER>
```

### 2. Install dependencies

```bash
pip install flask boto3
```

### 3. Configure the application

Set the bucket name and AWS region required by the application:

```text
S3_BUCKET=your-s3-bucket-name
AWS_REGION=us-east-1
```

Use an appropriate IAM role for the EC2 instance or another secure AWS credential method. Do not hardcode access keys in the source code.

### 4. Run the application

```bash
python app.py
```

Open the application using the EC2 public address or the URL configured for your deployment.

## Workflow

1. The user opens the web application.
2. The user selects a file and submits it.
3. The Flask application receives the file.
4. The application uploads the file to the configured S3 bucket.
5. S3 creates an object-created event.
6. The configured notification destination receives the event.
7. Amazon SNS sends an email to confirmed subscribers.

The exact flow depends on the event destinations and permissions configured in your AWS stack.

## Security Notes

- Assign only required IAM permissions to the EC2 instance.
- Keep the S3 bucket private unless public access is necessary.
- Restrict SSH access to trusted IP addresses.
- Never publish AWS credentials or passwords.
- Confirm the SNS email subscription before testing alerts.

## Future Improvements

- Validate file type and file size.
- Add user authentication.
- Show upload history.
- Improve error handling and logging.
- Add monitoring for application failures.

## Author

**[Your Name]**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [Your GitHub Profile](<YOUR_GITHUB_PROFILE_URL>)

---

Before publishing, replace the placeholders, add your own screenshots, and remove any service or feature that is not part of your actual implementation.
