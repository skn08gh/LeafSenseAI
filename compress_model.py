
import torch

# Load your original trained model checkpoint
checkpoint = torch.load(
    "plant_species_model.pth",
    map_location="cpu",
    weights_only=False
)

# Handle either a raw state_dict or a checkpoint dictionary
if isinstance(checkpoint, dict) and "model_state_dict" in checkpoint:
    weights = checkpoint["model_state_dict"]
elif isinstance(checkpoint, dict) and "state_dict" in checkpoint:
    weights = checkpoint["state_dict"]
else:
    weights = checkpoint

# Convert floating-point weights to FP16
for key in weights:
    if torch.is_tensor(weights[key]) and weights[key].is_floating_point():
        weights[key] = weights[key].half()

# Save the compressed model
if isinstance(checkpoint, dict) and "model_state_dict" in checkpoint:
    checkpoint["model_state_dict"] = weights
elif isinstance(checkpoint, dict) and "state_dict" in checkpoint:
    checkpoint["state_dict"] = weights
else:
    checkpoint = weights

torch.save(checkpoint, "plant_species_model_fp16.pth")

print("Model compressed successfully!")
