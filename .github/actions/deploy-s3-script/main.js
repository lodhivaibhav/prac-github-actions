// to use this we should have node js installed in our system

// then 
// 1. -- npm init -y
// 


// npm init -y initializes a new Node.js project by creating a package.json file with default values.
// Breakdown
// - npm → Node Package Manager.
// - init → Initializes a new project.
// - -y → Automatically answers Yes to all initialization questions


// This command installs three official GitHub Actions toolkit packages into your Node.js project.
// 2.  npm install @actions/core @actions/github @actions/exec




// Import the core package from GitHub Actions toolkit
const core = require('@actions/core');

// Import the GitHub package to access GitHub context and APIs
const github = require('@actions/github');

// Import the exec package to execute terminal commands
const exec = require('@actions/exec');

// Main function where our custom action logic will be written
function run() {
        

    // 1. Get input values from action.yml

    // Get the S3 bucket name (required: true means it must be provided)
    const bucket = core.getInput('bucket', { required: true });

    // Get the AWS region where the S3 bucket exists
    const bucketRegion = core.getInput('bucket-region', { required: true });

    // Get the local folder containing files to upload
    const distFolder = core.getInput('dist-folder', { required: true });


    // 2. Upload files to S3

    // Construct the S3 destination URI using the bucket name
    const s3Uri = `s3://${bucket}`;

    // Execute AWS CLI command to synchronize local files with the S3 bucket
    // --region specifies the AWS region
    exec.exec(`aws s3 sync ${distFolder} ${s3Uri} --region ${bucketRegion}`);



    // Construct the S3 static website URL using the bucket name and AWS region
    const websiteUrl = `http://${bucket}.s3-website.${bucketRegion}.amazonaws.com`;

    // Set website-url as an output of the custom GitHub Action
    core.setOutput('website-url', websiteUrl);

}

// Call the run function to execute our custom action
run();
