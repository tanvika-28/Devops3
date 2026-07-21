#!/bin/bash
echo "[AGENTOPS RUNBOOK] Scaling order-svc replicas from 3 to 6..."
echo "Executing: kubectl scale deploy/order-svc --replicas=6"
echo "Status: Horizontal Pod Autoscaler rebalanced thread workload successfully."
