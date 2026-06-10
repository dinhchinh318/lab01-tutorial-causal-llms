#!/usr/bin/env bash
set -e
SCENES=(
  Act01_Intro_Reliability
  Act02_Causal_Graphs
  Act03_Intervention_Simpson
  Act04_Evaluating_LLMs
  Act05_Causally_Understanding_LLMs
  Act06_Mediation_Conclusion
)
for S in "${SCENES[@]}"; do
  manim -pqh scenes/causality_for_llms_25min.py "$S"
done

echo "Rendered scenes. Concatenate mp4 files in media/videos/... with ffmpeg if needed."
