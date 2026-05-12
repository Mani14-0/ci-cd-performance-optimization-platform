#!/bin/bash

START=$(date +%s)

echo "Starting CI/CD benchmark simulation..."
echo "Building application..."
sleep 2

echo "Running validation checks..."
sleep 2

echo "Simulating deployment workflow..."
sleep 1

END=$(date +%s)
ELAPSED=$((END - START))

echo "Pipeline completed in $ELAPSED seconds"
echo "Benchmark complete"
