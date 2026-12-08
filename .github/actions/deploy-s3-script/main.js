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

    // Print a notice message in the GitHub Actions workflow logs
    core.notice('Hello from my custom JavaScript Action!');

}

// Call the run function to execute our custom action
run();
