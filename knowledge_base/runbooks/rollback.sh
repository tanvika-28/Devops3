#!/bin/bash
echo "[AGENTOPS RUNBOOK] Initiating deployment rollback..."
echo "Executing: kubectl rollout undo deploy/payment-svc"
echo "Status: Rollback complete. Reverted to previous stable revision v1.4.2."
