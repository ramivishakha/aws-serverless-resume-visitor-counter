# AWS Serverless Resume and Visitor Counter

## Project Overview
This project demonstrates a serverless personal resume website with an automated visitor counter using Amazon Web Services (AWS).

## AWS Services Used
- **Amazon S3:** Hosted the static resume website.
- **Amazon API Gateway:** Exposed the visitor counter API endpoint.
- **AWS Lambda:** Executed the Python visitor-counting function.
- **Amazon DynamoDB:** Stored the visitor count persistently.

## Architecture

Visitor / Web Browser  
↓  
Amazon S3 – Static Portfolio Website  
↓  
Amazon API Gateway – GET /count  
↓  
AWS Lambda – Python Function  
↓  
Amazon DynamoDB – VisitorCounter Table

## Features
- Static resume and portfolio website.
- Serverless visitor-counting functionality.
- Persistent visitor count stored in DynamoDB.
- API integration using API Gateway and Lambda.

## Learning Outcomes
- Learned how to host a static website using Amazon S3.
- Practised creating and deploying an AWS Lambda function.
- Integrated API Gateway with Lambda.
- Stored and updated data using DynamoDB.
- Understood a basic serverless architecture.

## Project Status
The AWS deployment has been decommissioned after the project demonstration. The source code and project documentation are retained here for learning and portfolio purposes.

## Disclaimer
The visitor counter counts API requests/page loads, not verified unique visitors. The live AWS endpoint is no longer available after decommissioning.

## Author
Vishakha Rami  
B.Sc. Information Technology  
GitHub: https://github.com/ramivishaksha  
LinkedIn: https://www.linkedin.com/in/vishakha-rami-0531bb322/
