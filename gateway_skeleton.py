"""
AI Commons — Minimal Open AI Gateway Skeleton

This is an early scaffolding example for the AI Commons project.
It demonstrates vendor-neutral model routing and basic policy checks.

Status: Concept / early prototype
Not production-ready. Intended to show the architectural direction
for the Mozilla Foundation Fellowship proposal.

License: MIT
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any
import time


@dataclass
class ModelConfig:
    """Configuration for a single model endpoint."""
    name: str
    provider: str          # e.g., "local", "openai", "anthropic", "ollama"
    endpoint: str
    requires_data_control: bool = True
    estimated_cost_per_1k: float = 0.0


@dataclass
class GatewayPolicy:
    """Institutional policy enforced by the gateway."""
    allow_cloud_models: bool = True
    require_logging: bool = True
    max_cost_per_request: Optional[float] = None
    allowed_use_cases: Optional[list] = None


class OpenAIGateway:
    """
    Minimal vendor-neutral gateway.
    
    In a full implementation this would:
    - Route requests to local or cloud models
    - Enforce institutional data-control policies
    - Log requests for audit
    - Support model switching without application changes
    """

    def __init__(self, policy: GatewayPolicy):
        self.policy = policy
        self.models: Dict[str, ModelConfig] = {}
        self.request_log: list = []

    def register_model(self, config: ModelConfig):
        """Register a model that the institution is willing to use."""
        self.models[config.name] = config
        print(f"Registered model: {config.name} ({config.provider})")

    def route(self, prompt: str, preferred_model: Optional[str] = None,
              use_case: str = "general") -> Dict[str, Any]:
        """
        Route a request according to institutional policy.
        
        Returns a response dictionary (simulated in this skeleton).
        """
        # Policy check: use case
        if (self.policy.allowed_use_cases and
                use_case not in self.policy.allowed_use_cases):
            return {
                "error": "Use case not allowed by institutional policy",
                "use_case": use_case
            }

        # Select model
        model_name = preferred_model or self._select_default_model()
        if model_name not in self.models:
            return {"error": f"Model '{model_name}' is not registered"}

        model = self.models[model_name]

        # Policy check: cloud models
        if model.provider != "local" and not self.policy.allow_cloud_models:
            return {
                "error": "Cloud models are disabled by institutional policy",
                "model": model_name
            }

        # Simulate request (replace with real API call in full version)
        response_text = self._simulate_model_call(model, prompt)

        # Log for audit
        log_entry = {
            "timestamp": time.time(),
            "model": model_name,
            "provider": model.provider,
            "use_case": use_case,
            "prompt_length": len(prompt),
            "logged": self.policy.require_logging
        }
        if self.policy.require_logging:
            self.request_log.append(log_entry)

        return {
            "model": model_name,
            "provider": model.provider,
            "response": response_text,
            "logged": self.policy.require_logging
        }

    def _select_default_model(self) -> str:
        """Prefer local models when available."""
        for name, config in self.models.items():
            if config.provider == "local":
                return name
        # Fall back to first registered model
        return next(iter(self.models)) if self.models else ""

    def _simulate_model_call(self, model: ModelConfig, prompt: str) -> str:
        """Placeholder for actual model invocation."""
        return (
            f"[Simulated response from {model.name} ({model.provider})] "
            f"Received prompt of {len(prompt)} characters. "
            "In a full implementation this would call the real model endpoint "
            "under the institution's data-control policy."
        )

    def get_audit_log(self) -> list:
        """Return the institutional audit log."""
        return self.request_log.copy()


# ---------------------------------------------------------------------------
# Example usage (for demonstration / documentation)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("AI Commons — Open AI Gateway Skeleton\n")

    # Institutional policy
    policy = GatewayPolicy(
        allow_cloud_models=True,
        require_logging=True,
        allowed_use_cases=["education", "research", "admin"]
    )

    gateway = OpenAIGateway(policy)

    # Register models the institution controls or permits
    gateway.register_model(ModelConfig(
        name="local-llama",
        provider="local",
        endpoint="http://localhost:11434"
    ))
    gateway.register_model(ModelConfig(
        name="cloud-model-a",
        provider="openai",
        endpoint="https://api.example.com/v1",
        estimated_cost_per_1k=0.002
    ))

    # Example request
    result = gateway.route(
        prompt="Explain the water cycle for a community college biology class.",
        preferred_model="local-llama",
        use_case="education"
    )

    print("\n--- Response ---")
    print(result)

    print("\n--- Audit log ---")
    for entry in gateway.get_audit_log():
        print(entry)
