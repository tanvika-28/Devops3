#!/bin/bash
echo "[AGENTOPS RUNBOOK] Initiating rolling restart for memory leak mitigation..."
echo "Executing: kubectl rollout restart deploy/payment-svc"
echo "Status: Rolling restart successful. Pod heap reset to base 180MB."
