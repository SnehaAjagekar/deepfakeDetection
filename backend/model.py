import torch
import torch.nn as nn
import timm
import os

# =========================
# Model Definition
# =========================
class DeepfakeDetector(nn.Module):
    def __init__(self, dropout=0.3, hidden_dim=256, backbone_features=1280):
        super().__init__()

        # EfficientNet-B0 backbone
        self.backbone = timm.create_model(
            'efficientnet_b0',
            pretrained=False,   # Keep False when loading trained weights
            num_classes=0       # Remove classifier
        )

        n_features = self.backbone.num_features  # 1280

        # Custom classifier with configurable hidden dimension
        self.classifier = nn.Sequential(
            nn.Dropout(dropout),
            nn.Linear(n_features, hidden_dim),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(hidden_dim, 1)
        )

    def forward(self, x):
        features = self.backbone(x)
        return self.classifier(features)


class DeepfakeDetectorCombined(nn.Module):
    """Variant with larger classifier for combined model"""
    def __init__(self, dropout=0.3):
        super().__init__()

        # EfficientNet-B0 backbone
        self.backbone = timm.create_model(
            'efficientnet_b0',
            pretrained=False,
            num_classes=0
        )

        n_features = self.backbone.num_features  # 1280

        # Larger classifier for combined model
        self.classifier = nn.Sequential(
            nn.Dropout(dropout),
            nn.Linear(n_features, 512),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(512, 1)
        )

    def forward(self, x):
        features = self.backbone(x)
        return self.classifier(features)


class DeepfakeDetectorB1(nn.Module):
    """EfficientNet-B1 variant for models trained with B1 backbone"""
    def __init__(self, dropout=0.3):
        super().__init__()

        # EfficientNet-B1 backbone (1536 features)
        self.backbone = timm.create_model(
            'efficientnet_b1',
            pretrained=False,
            num_classes=0
        )

        n_features = self.backbone.num_features  # 1536

        # Larger classifier for combined model
        self.classifier = nn.Sequential(
            nn.Dropout(dropout),
            nn.Linear(n_features, 512),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(512, 1)
        )

    def forward(self, x):
        features = self.backbone(x)
        return self.classifier(features)


class DeepfakeDetectorB3(nn.Module):
    """EfficientNet-B3 variant - matches training code architecture"""
    def __init__(self, dropout=0.3):
        super().__init__()

        # EfficientNet-B3 backbone (1536 features)
        self.backbone = timm.create_model(
            'efficientnet_b3',
            pretrained=True,
            num_classes=0
        )

        n_features = self.backbone.num_features  # 1536

        # Classifier matching training code: 1536 -> 512 -> 256 -> 1
        self.classifier = nn.Sequential(
            nn.Dropout(dropout),
            nn.Linear(n_features, 512),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Dropout(0.1),
            nn.Linear(256, 1)
        )

    def forward(self, x):
        features = self.backbone(x)
        return self.classifier(features)


# =========================
# Load Model Function
# =========================
def load_model(model_path, device):
    """Load model from checkpoint - handles multiple architectures"""

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")

    try:
        checkpoint = torch.load(model_path, map_location=device)

        # Case 1: Entire model saved as full object
        if isinstance(checkpoint, nn.Module):
            model = checkpoint
            model.to(device)
            model.eval()
            print("✓ Model loaded successfully (full model object)")
            return model

        # Case 2: State dict saved
        elif isinstance(checkpoint, dict):
            # Extract state_dict if wrapped
            if 'state_dict' in checkpoint:
                state_dict = checkpoint['state_dict']
            else:
                state_dict = checkpoint

            # Detect model architecture from state_dict
            model = None
            
            # Detect backbone variant (B0 vs B1 vs B3) and hidden dimension
            is_b1 = False
            is_b3 = False
            hidden_dim = 256
            
            try:
                # Check classifier.1.weight shape to determine backbone variant
                if 'classifier.1.weight' in state_dict:
                    weight_shape = state_dict['classifier.1.weight'].shape
                    hidden_dim = weight_shape[0]  # First dimension is hidden_dim
                    backbone_features = weight_shape[1]  # Second dimension is backbone output features
                    
                    # Determine if B3 variant - check for extra classifier layers
                    if 'classifier.4.weight' in state_dict:
                        # B3 has: Linear(1536->512), Linear(512->256), Linear(256->1)
                        is_b3 = True
                        print(f"✓ Detected EfficientNet-B3 variant (backbone_features={backbone_features}, has 3 linear layers)")
                    elif backbone_features == 1536:
                        # B1 has 1536 features but only: Linear(1536->512), Linear(512->1)
                        is_b1 = True
                        print(f"✓ Detected EfficientNet-B1 variant (backbone_features={backbone_features}, has 2 linear layers)")
                    elif backbone_features == 1280:
                        print(f"✓ Detected EfficientNet-B0 variant (backbone_features={backbone_features})")
            except Exception as e:
                print(f"⚠ Warning: Could not auto-detect model variant: {e}")
                pass

            # Create model with detected architecture
            if is_b3:
                model = DeepfakeDetectorB3()
                print("📦 Using DeepfakeDetectorB3 architecture")
            elif is_b1:
                model = DeepfakeDetectorB1()
                print("📦 Using DeepfakeDetectorB1 architecture")
            else:
                model = DeepfakeDetectorCombined()
                print("📦 Using DeepfakeDetectorCombined architecture")
            
            # Load state dict with flexible matching
            try:
                model.load_state_dict(state_dict, strict=True)
                print("✓ Model loaded successfully (strict match)")
            except RuntimeError as e:
                print(f"⚠ Strict loading failed, using flexible loading...")
                try:
                    incompatible_keys = model.load_state_dict(state_dict, strict=False)
                    if incompatible_keys.missing_keys:
                        print(f"  Missing keys: {len(incompatible_keys.missing_keys)}")
                    if incompatible_keys.unexpected_keys:
                        print(f"  Unexpected keys: {len(incompatible_keys.unexpected_keys)}")
                    print("✓ Model loaded with flexible matching")
                except Exception as e2:
                    raise RuntimeError(f"Failed to load model: {str(e2)}")

            model.to(device)
            model.eval()
            return model

        else:
            raise ValueError("Unsupported checkpoint format")

    except Exception as e:
        raise RuntimeError(f"Failed to load model: {str(e)}")


# =========================
# Example Usage (MAIN)
# =========================
if __name__ == "__main__":

    # Device setup
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    # Path to your trained model
    MODEL_PATH = "best_model.pth"   # Change if needed

    # Load model
    model = load_model(MODEL_PATH, device)

    # Test: print first weight
    first_weight = next(model.parameters()).data.flatten()[0].item()
    print(f"First weight value: {first_weight}")