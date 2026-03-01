#!/bin/bash

echo "Starting Pipeline Builder..."
echo ""
echo "Installing dependencies if needed..."
cd frontend
npm install

echo ""
echo "Starting both servers..."
npm run start:all
