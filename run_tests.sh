#!/bin/bash

# Test runner script for JMCB User Management API
# Usage: ./run_tests.sh [options]

set -e

echo "🧪 JMCB Test Runner"
echo "=================="

# Navigate to project root
cd "$(dirname "$0")"

# Check if we're in a virtual environment or use uv
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "📦 Installing dependencies with uv..."
    cd backend
    uv pip install -e ".[test]"
    cd ..
else
    echo "📦 Using existing virtual environment: $VIRTUAL_ENV"
fi

# Parse command line arguments
TEST_TYPE="all"
COVERAGE=false
VERBOSE=false
PARALLEL=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --unit)
            TEST_TYPE="unit"
            shift
            ;;
        --integration)
            TEST_TYPE="integration"
            shift
            ;;
        --auth)
            TEST_TYPE="auth"
            shift
            ;;
        --service)
            TEST_TYPE="service"
            shift
            ;;
        --admin)
            TEST_TYPE="admin"
            shift
            ;;
        --coverage)
            COVERAGE=true
            shift
            ;;
        --verbose|-v)
            VERBOSE=true
            shift
            ;;
        --parallel|-j)
            PARALLEL=true
            shift
            ;;
        --help|-h)
            echo "Usage: $0 [options]"
            echo "Options:"
            echo "  --unit        Run unit tests only"
            echo "  --integration Run integration tests only"
            echo "  --auth        Run authentication tests only"
            echo "  --service     Run service layer tests only"
            echo "  --admin       Run admin tests only"
            echo "  --coverage    Generate coverage report"
            echo "  --verbose, -v Verbose output"
            echo "  --parallel, -j Run tests in parallel"
            echo "  --help, -h    Show this help"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            echo "Use --help for usage information"
            exit 1
            ;;
    esac
done

# Build pytest command
PYTEST_CMD="pytest"

# Add verbosity
if [[ "$VERBOSE" == true ]]; then
    PYTEST_CMD="$PYTEST_CMD -v"
fi

# Add parallel execution
if [[ "$PARALLEL" == true ]]; then
    PYTEST_CMD="$PYTEST_CMD -n auto"
fi

# Add coverage
if [[ "$COVERAGE" == true ]]; then
    PYTEST_CMD="$PYTEST_CMD --cov=backend --cov-report=html --cov-report=term-missing"
fi

# Add test selection
case $TEST_TYPE in
    "unit")
        PYTEST_CMD="$PYTEST_CMD -m unit"
        echo "🎯 Running unit tests..."
        ;;
    "integration")
        PYTEST_CMD="$PYTEST_CMD -m integration"
        echo "🔗 Running integration tests..."
        ;;
    "auth")
        PYTEST_CMD="$PYTEST_CMD -m auth"
        echo "🔐 Running authentication tests..."
        ;;
    "service")
        PYTEST_CMD="$PYTEST_CMD -m service"
        echo "⚙️  Running service layer tests..."
        ;;
    "admin")
        PYTEST_CMD="$PYTEST_CMD -m admin"
        echo "👑 Running admin tests..."
        ;;
    "all")
        echo "🚀 Running all tests..."
        ;;
esac

# Run tests
echo "Command: $PYTEST_CMD"
echo ""

if [[ -z "$VIRTUAL_ENV" ]]; then
    cd backend
    uv run $PYTEST_CMD ../tests/
    TEST_EXIT_CODE=$?
    cd ..
else
    $PYTEST_CMD tests/
    TEST_EXIT_CODE=$?
fi

echo ""
echo "================="

if [[ $TEST_EXIT_CODE -eq 0 ]]; then
    echo "✅ All tests passed!"
    
    if [[ "$COVERAGE" == true ]]; then
        echo "📊 Coverage report generated in htmlcov/"
        echo "   Open htmlcov/index.html in your browser"
    fi
else
    echo "❌ Some tests failed!"
fi

echo "🏁 Test run complete"
exit $TEST_EXIT_CODE