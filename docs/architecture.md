# Logical architecture

```mermaid
flowchart TD
 A[Scan request] --> B[Unix socket]
 B --> C[Dual camera capture]
 C --> D[Persistent AI worker]
 D --> E[MobileCLIP-S0]
 E --> F{Verification needed?}
 F -->|Yes| G[Gemini API]
 F -->|No| H[Waste guidance]
 G --> H
```

Reconstructed web preview and LCD/button interfaces are included; exact original implementations were not recovered.
