import torch

def muon_spectral_update(
    parameter: torch.Tensor, gradient: torch.Tensor,
    previous_momentum: torch.Tensor, momentum_coefficient: int | float,
    learning_rate: int | float,
) -> dict:
    """
    Returns a dict of tensors: new_parameter, new_momentum, orthogonalized_update.
    """
    momentum = momentum_coefficient * previous_momentum + gradient
    u, _, vh = torch.linalg.svd(momentum.float(), full_matrices=False)
    update = (u @ vh).to(parameter.dtype)
    return {
        "new_parameter": parameter - learning_rate * update,
        "new_momentum": momentum,
        "orthogonalized_update": update,
    }
