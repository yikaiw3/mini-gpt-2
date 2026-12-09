"""Smoke test for the project environment and debugger."""

import sys

import torch
import transformers


def main() -> None:
    left = torch.tensor([[1, 2], [3, 4]], device="cpu")
    right = torch.tensor([[5, 6], [7, 8]], device="cpu")
    product = torch.matmul(left, right)
    assert product.tolist() == [[19, 22], [43, 50]]
    assert tuple(product.shape) == (2, 2)
    assert product.device.type == "cpu" and torch.version.cuda is None
    config = transformers.GPT2Config()
    print(f"Interpreter: {sys.executable}")
    print(f"Python {sys.version.split()[0]} | PyTorch {torch.__version__} | Transformers {transformers.__version__}")
    print(f"CPU: {product.device} | shape: {tuple(product.shape)} | result: {product.tolist()} | config: {config.model_type}")


if __name__ == "__main__":
    main()
