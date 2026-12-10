
import mimetypes
import os
import boto3
from botocore.config import Config


def run():

    # 1. Get input values provided by action.yml
    # GitHub automatically exposes action inputs as environment variables.

    bucket = os.environ['INPUT_BUCKET']
    bucket_region = os.environ['INPUT_BUCKET-REGION']
    dist_folder = os.environ['INPUT_DIST-FOLDER']

    # 2. Configure AWS client with the specified bucket region
    configuration = Config(region_name=bucket_region)

    # 3. Create an S3 client using boto3
    s3_client = boto3.client('s3', config=configuration)

    # 4. Walk through the distribution folder and its subdirectories
    for root, subdirs, files in os.walk(dist_folder):

        # Iterate over every file found
        for file in files:

            # Construct the local file path
            file_path = os.path.join(root, file)

            content_type, _ = mimetypes.guess_type(file_path)
            extra_args = {}
            if content_type:
                extra_args["ContentType"] = content_type

            # Upload the file to the specified S3 bucket
            s3_client.upload_file(file_path, bucket, file, ExtraArgs=extra_args or None)

    # 5. Construct the S3 static website URL
    website_url = f'http://{bucket}.s3-website.{bucket_region}.amazonaws.com'

    # 6. Set the output so the GitHub workflow can access the website URL
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output_file:
        output_file.write(f'website-url={website_url}\n')


if __name__ == '__main__':
    run()
