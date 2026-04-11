#!/bin/bash

SESSION="edge-ai"

tmux new-session -d -s $SESSION

# Core services
tmux rename-window -t $SESSION:0 'core'
tmux send-keys "sudo systemctl start mosquitto" C-m
tmux split-window -h
tmux send-keys "sudo systemctl start redis-server" C-m

# Backend
tmux new-window -t $SESSION -n 'backend'
tmux send-keys "cd ~/edge-ai-system/pi && python3 api_server.py" C-m
tmux split-window -h
tmux send-keys "bash run_with_restart.sh" C-m

# Agent
tmux new-window -t $SESSION -n 'agent'
tmux send-keys "cd ~ && ./picoclaw gateway" C-m

# Frontend
tmux new-window -t $SESSION -n 'frontend'
tmux send-keys "cd ~/edge-ai-system/dashboard && npm run dev -- --host" C-m

tmux attach-session -t $SESSION