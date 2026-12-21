
import json
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")

# Select DynamoDB table
table = dynamodb.Table("VisitorCounter")


def lambda_handler(event, context):
    try:
        # Increment visitor count by 1
        response = table.update_item(
            Key={
                "VisitorId": "portfolio"
            },
            UpdateExpression="ADD #count :increment",
            ExpressionAttributeNames={
                "#count": "count"
            },
            ExpressionAttributeValues={
                ":increment": 1
            },
            ReturnValues="UPDATED_NEW"
        )

        # Get updated count
        visitor_count = int(response["Attributes"]["count"])

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "GET,OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type"
            },
            "body": json.dumps({
                "message": "Visitor count updated successfully",
                "count": visitor_count
            })
        }

    except Exception as error:
        print("Error:", str(error))

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "message": "Unable to update visitor count"
            })
        }
