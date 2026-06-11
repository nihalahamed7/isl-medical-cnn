"""
ISL Medical Sign Recognition - Main Orchestration Script
=======================================================

This script provides a simple interface to run the ISL recognition pipeline:
1. Data Preprocessing
2. Model Training
3. Model Evaluation
4. Real-time Prediction

Usage:
    python main.py [command]

Commands:
    preprocess  - Run data preprocessing
    train       - Train the model
    evaluate    - Evaluate the model
    predict     - Run real-time prediction
    all         - Run all steps in sequence
    help        - Show this help message

If no command is provided, shows an interactive menu.
"""

import sys
import os
import subprocess

def run_script(script_path, description):
    """Run a Python script and handle errors"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"{'='*50}")

    try:
        # Use the configured Python executable
        python_cmd = "C:/Users/nihal/anaconda3/python.exe"
        result = subprocess.run([python_cmd, script_path], check=True, cwd=os.getcwd())
        print(f"[OK] {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] {description} failed with exit code {e.returncode}")
        return False
    except FileNotFoundError:
        print(f"[ERROR] Script not found: {script_path}")
        return False

def show_menu():
    """Display interactive menu"""
    print("\nISL Medical Sign Recognition System")
    print("=" * 40)
    print("1. Preprocess Data")
    print("2. Train Model")
    print("3. Evaluate Model")
    print("4. Run Real-time Prediction")
    print("5. Run All Steps")
    print("6. Exit")
    print("=" * 40)

    while True:
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '1':
                return 'preprocess'
            elif choice == '2':
                return 'train'
            elif choice == '3':
                return 'evaluate'
            elif choice == '4':
                return 'predict'
            elif choice == '5':
                return 'all'
            elif choice == '6':
                return 'exit'
            else:
                print("Invalid choice. Please enter 1-6.")
        except KeyboardInterrupt:
            print("\nExiting...")
            return 'exit'

def main():
    """Main function"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
    else:
        command = show_menu()

    if command == 'exit':
        print("Goodbye!")
        return

    if command == 'help' or command not in ['preprocess', 'train', 'evaluate', 'predict', 'all']:
        print(__doc__)
        return

    # Define script paths
    scripts = {
        'preprocess': ('src/data_preprocessing.py', 'Data Preprocessing'),
        'train': ('src/train.py', 'Model Training'),
        'evaluate': ('src/evaluate.py', 'Model Evaluation'),
        'predict': ('src/real_time_predict.py', 'Real-time Prediction')
    }

    if command == 'all':
        # Run all steps in sequence
        steps = ['preprocess', 'train', 'evaluate', 'predict']
        for step in steps:
            script_path, description = scripts[step]
            if not run_script(script_path, description):
                print(f"\nPipeline stopped at {description}")
                break
        else:
            print("\n[OK] All steps completed successfully!")
    else:
        # Run single step
        script_path, description = scripts[command]
        run_script(script_path, description)

if __name__ == "__main__":
    main()
