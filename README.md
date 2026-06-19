# MedTrack: AWS Cloud-Enabled HealthCare Management System

MedTrack is a modern healthcare management platform built with Flask and integrated with AWS services.

## Features
- **Patient Dashboard**: Manage health records and book appointments.
- **Doctor Dashboard**: Track patient consultations and metrics.
- **AWS Integration**:
  - **DynamoDB**: Scalable NoSQL storage for appointments.
  - **S3**: Secure object storage for patient files and reports.
- **Premium UI**: Modern, glassmorphic design system using Vanilla CSS.

## Prerequisites
- Python 3.8+
- AWS Account with IAM credentials.
- AWS CLI configured or `.env` file with access keys.

## Setup Instructions

### 1. Clone the repository
```bash
# Navigate to the project directory
cd "aws medtrack"
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. AWS Resource Setup
- **DynamoDB**: Create a table named `MedTrackAppointments` with `appointment_id` as the Partition Key.
- **S3**: Create a bucket named `medtrack-patient-files`.

### 4. Configuration
Create a `.env` file in the root directory:
```env
AWS_REGION=us-east-1
DYNAMODB_TABLE=MedTrackAppointments
S3_BUCKET=medtrack-patient-files
SECRET_KEY=your_secret_key
```

### 5. Run the Application
```bash
python app.py
```
Access the app at `http://127.0.0.1:5000`.
