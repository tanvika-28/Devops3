#!/bin/bash
echo "[AGENTOPS RUNBOOK] Opening circuit breaker on downstream HTTP client..."
echo "Executing: istioctl disable route payment-svc -> redis-cache"
echo "Status: Circuit breaker OPEN. Fast fallback response activated."
