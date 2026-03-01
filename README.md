# Pre-trained Image Classifier to Identify Dog Breeds

A Python application that uses pre-trained Convolutional Neural Networks (CNNs) to classify pet images, identify dog breeds, and evaluate classifier performance across different model architectures.

## Overview

This project compares the performance of three different pre-trained CNN models:
- **VGG** - Visual Geometry Group
- **ResNet** - Residual Networks
- **AlexNet** - Classical deep learning architecture

The classifier:
1. Extracts pet labels from image filenames
2. Uses a pre-trained CNN to classify images
3. Compares classifications against ground truth
4. Calculates performance statistics
5. Generates detailed results and performance metrics

## Project Structure

```
├── README.md                           # This file
├── check_images.py                     # Main entry point
├── get_input_args.py                   # Command-line argument parser
├── get_pet_labels.py                   # Extracts labels from filenames
├── classify_images.py                  # CNN image classification
├── classifier.py                       # Classifier wrapper
├── adjust_results4_isadog.py          # Adjusts results for dog/not-a-dog classification
├── calculates_results_stats.py        # Calculates performance statistics
├── print_results.py                    # Prints results and metrics
├── print_functions_for_lab_checks.py  # Utility print functions
├── dognames.txt                        # List of dog breed names
├── imagenet1000_clsid_to_human.txt    # ImageNet class ID mappings
├── pet_images/                         # Sample pet images for testing
├── uploaded_images/                    # Folder for user-uploaded images
└── requirements.txt                    # Python dependencies
```

## Installation

### Prerequisites
- Python 3.6 or higher
- Virtual environment (recommended)

### Setup

1. **Clone the repository** (if not already done):
   ```bash
   git clone https://github.com/Julielaeva24/AI.git
   cd "Pre-trained Image Classifier to Identify Dog Breeds"
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1  # Windows PowerShell
   # or
   source .venv/bin/activate   # Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   pip install torch torchvision pillow
   ```

## Usage

### Basic Command

```bash
python check_images.py
```

This runs with default parameters:
- Image folder: `pet_images/`
- CNN model: `vgg`
- Dog names file: `dognames.txt`

### Advanced Usage

Run with custom parameters:

```bash
python check_images.py --dir pet_images --arch resnet --dogfile dognames.txt
```

### Command-Line Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--dir` | `pet_images/` | Path to folder containing images to classify |
| `--arch` | `vgg` | CNN model architecture: `vgg`, `resnet`, or `alexnet` |
| `--dogfile` | `dognames.txt` | Text file containing dog breed names (one per line) |

### Examples

Classify images using ResNet:
```bash
python check_images.py --arch resnet
```

Classify images from a custom folder using AlexNet:
```bash
python check_images.py --dir uploaded_images --arch alexnet
```

Classify with custom dog names file:
```bash
python check_images.py --dogfile my_dog_breeds.txt
```

## Output

The program generates:

- **Console output**: Classification results, performance statistics, and summary metrics
- **Text files**: Results for each model architecture (`vgg_pet-images.txt`, `resnet_pet-images.txt`, `alexnet_pet-images.txt`)
- **Performance metrics**:
  - Correct classifications
  - Incorrect classifications
  - Breed classification accuracy
  - Dog/Not-a-dog classification accuracy
  - Execution time

## Features

✅ Multi-model architecture comparison  
✅ Dog breed identification  
✅ Dog vs. non-dog classification  
✅ Detailed performance statistics  
✅ Incorrect classification reporting  
✅ Runtime tracking  
✅ Configurable image directories  
✅ Support for custom dog breed lists  

## Requirements

- Python 3.6+
- PyTorch
- torchvision
- Pillow (PIL)

Install with:
```bash
pip install torch torchvision pillow
```

## Example Workflow

1. **Prepare images** in `pet_images/` or a custom folder (filename should indicate the pet, e.g., `Labrador_01.jpg`)

2. **Run classification** with your chosen model:
   ```bash
   python check_images.py --arch vgg
   ```

3. **Review results** in console output and generated text files

4. **Compare models** by running with different architectures:
   ```bash
   python check_images.py --arch resnet
   python check_images.py --arch alexnet
   ```

## Key Files

- **check_images.py** - Main orchestrator script
- **classifier.py** - Wrapper for CNN classification functions
- **get_pet_labels.py** - Extracts ground truth labels from filenames
- **classify_images.py** - Performs image classification using loaded models
- **adjust_results4_isadog.py** - Refines dog/not-dog classifications
- **calculates_results_stats.py** - Computes accuracy and performance metrics

## Performance Considerations

- **First run** may take longer as models are downloaded (~500MB total)
- GPU recommended for faster processing (if available)
- Processing time varies by image count and model size

## Troubleshooting

**PowerShell script execution error:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
```

**Missing dependencies:**
```bash
pip install --upgrade torch torchvision pillow
```

**Activation script not found:**
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## License

This project is part of an AI learning program.

## Author

**Julielaeva24**  
Email: konop2489@gmail.com  
GitHub: [Julielaeva24](https://github.com/Julielaeva24)

## Version

- **v1.0.0** - Initial release with VGG, ResNet, and AlexNet support
