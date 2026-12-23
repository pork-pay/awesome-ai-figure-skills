# Follow Along, Stay on Track

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

**Awesome AI Figure Skills** helps you find the right tools for architecture diagrams, agent workflows, post-training figures, and reproducible plots.

[![GitHub stars](https://img.shields.io/github/stars/pork-pay/awesome-ai-figure-skills?style=flat)](https://github.com/pork-pay/awesome-ai-figure-skills/stargazers)
[![Daily Stars refresh](https://github.com/pork-pay/awesome-ai-figure-skills/actions/workflows/stars.yml/badge.svg)](https://github.com/pork-pay/awesome-ai-figure-skills/actions/workflows/stars.yml)

[![Figure skill showcase cycling through FlashAttention, Agent + MCP, and LoRA examples](assets/figures/skill-showcase.gif)](#figure-gallery)

[Figure gallery](#figure-gallery) · [Start here](#start-here) · [Full catalog](#figure-skills-and-generators) · [Contribute](#contribute)

<!-- stars:start -->
## 🏆 Category Leaders

**Most stars in this catalog** · [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) · **137,900 ★**

| Category | #1 Repository | Stars | Full ranking |
| --- | --- | ---: | --- |
| Editable Diagrams and Vector Tools | [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 137,900 | [View all →](#editable-diagrams-and-vector-tools) |
| Agent Figures and Workflows | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96,161 | [View all →](#agent-figures-and-workflows) |
| Post-Training Methods and Systems | [unslothai/unsloth](https://github.com/unslothai/unsloth) | 84,989 | [View all →](#post-training-methods-and-systems) |
| Figure Skills and Generators | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 83,678 | [View all →](#figure-skills-and-generators) |
| Neural Network Diagrams | [openai/CLIP](https://github.com/openai/CLIP) | 34,751 | [View all →](#neural-network-diagrams) |
| Results Plots and Figure Reproduction | [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 23,615 | [View all →](#results-plots-and-figure-reproduction) |
| Figure Generation Research and Benchmarks | [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,677 | [View all →](#figure-generation-research-and-benchmarks) |

Updated 2026-12-23 (UTC+8)

<!-- stars:end -->

## Figure gallery

<p align="center">
  <a href="assets/figures/flash-attention.png"><img src="assets/figures/flash-attention.png" width="31%" alt="FlashAttention diagram with memory hierarchy, tiling, and fused operations"></a>
  <a href="assets/figures/agent-mcp-stack.png"><img src="assets/figures/agent-mcp-stack.png" width="31%" alt="Agent and MCP stack with tool calls routed to three services"></a>
  <a href="assets/figures/lora.png"><img src="assets/figures/lora.png" width="31%" alt="LoRA training with low-rank factors alongside pretrained weights, followed by merged weights"></a>
</p>

OpenTikZ examples with editable TikZ sources · [FlashAttention](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/examples/flash-attention) · [Agent + MCP](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/templates/agent-mcp-stack) · [LoRA](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/examples/lora) · [Credits](assets/figures/CREDITS.md)

## Start here

| If you need… | Try… | Output |
| --- | --- | --- |
| A LaTeX-native neural network diagram | [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) | Editable TikZ and LaTeX sources |
| A diagram with draggable modules and connectors | [Next AI Draw.io](https://github.com/DayuanJiang/next-ai-draw-io) or [Draw.io Skill](https://github.com/Agents365-ai/drawio-skill) | Native draw.io |
| A method overview in a PowerPoint deck | [Paper2Any](https://github.com/OpenDCAI/Paper2Any) | Editable PowerPoint slides |
| A vector diagram for concept or architecture figures | [Diagram Design](https://github.com/cathrynlavery/diagram-design) | Self-contained HTML with SVG |
| A reference-guided visual draft | [PaperBanana](https://github.com/llmsresearch/paperbanana) | Diagram drafts and a reference-driven workflow |
| A polished multi-panel manuscript figure | [Nature Figure](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/README.md) | Python or R sources and vector export |
| Results plots backed by your data | [paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) and [Matplotlib](https://github.com/matplotlib/matplotlib) | Reproducible plotting code |

Ranked entries have **1,000+ GitHub Stars at review time** and upstream documentation, a paper, or examples relevant to paper figures. Method repositories are included when they provide a concrete reference for drawing or verifying a figure.

GitHub Actions refreshes Stars daily at 01:23 UTC.

## Figure Skills and Generators

Installable skills, paper-to-figure systems, and related indexes.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 83,678 | Draw editorial architecture, process, and system diagrams as self-contained HTML with SVG. [Official gallery](https://cathrynlavery.github.io/diagram-design/) |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,436 | Scientific schematics and code-based visualization skills. [Schematics guide](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/docs/skill-guides/scientific-schematics.md) |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 57,989 | Create and audit publication figures in Python or R, including multi-panel layouts and vector export. [Figure skill guide](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/README.md) |
| [DayuanJiang/next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io) | 37,673 | Create and revise native draw.io diagrams through chat or MCP. [Demos and setup](https://github.com/DayuanJiang/next-ai-draw-io#readme) |
| [yizhiyanhua-ai/fireworks-tech-graph](https://github.com/yizhiyanhua-ai/fireworks-tech-graph) | 12,235 | Draw technical and agent workflow diagrams from text with SVG and PNG output. [Examples and setup](https://github.com/yizhiyanhua-ai/fireworks-tech-graph#readme) |
| [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | 11,446 | Turn descriptions or source code into editable draw.io architecture diagrams with validation. [Source examples and exports](https://github.com/Agents365-ai/drawio-skill#readme) |
| [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | 8,110 | Reference-driven scientific illustration. [Paper](https://arxiv.org/abs/2601.23265) · [Official implementation](https://github.com/google-research/papervizagent) |
| [Haojae/scipilot-figure-skill](https://github.com/Haojae/scipilot-figure-skill) | 3,184 | Scientific figure skill for Claude Code. [Examples and setup](https://github.com/Haojae/scipilot-figure-skill#readme) |
| [OpenDCAI/Paper2Any](https://github.com/OpenDCAI/Paper2Any) | 2,835 | Generate editable paper diagrams, roadmaps, and slides. [Demos and export formats](https://github.com/OpenDCAI/Paper2Any#readme) |
| [yctimlin/mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw) | 2,777 | Draw and revise editable Excalidraw diagrams through an agent with a live canvas. [Setup and examples](https://github.com/yctimlin/mcp_excalidraw#readme) |
| [llmsresearch/paperbanana](https://github.com/llmsresearch/paperbanana) | 2,546 | Community PaperBanana implementation with CLI, MCP, and Claude Code skills |
| [ResearAI/AutoFigure](https://github.com/ResearAI/AutoFigure) | 1,980 | Generate illustrations from scientific text |
| [yejy53/Editable-Design](https://github.com/yejy53/Editable-Design) | 1,249 | Reference-driven editable design workflow |
| [Trae1ounG/paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) | 1,059 | Recreate paper figures and plots from conference examples |

## Neural Network Diagrams

Draw architectures and cross-check model operators, tensor shapes, and connections.

| Repository | Stars | Use case |
| --- | ---: | --- |

| [openai/CLIP](https://github.com/openai/CLIP) | 34,751 | Reference for figures of dual encoders and contrastive pretraining. [ICML paper](https://proceedings.mlr.press/v139/radford21a.html) |
| [lutzroeder/netron](https://github.com/lutzroeder/netron) | 33,813 | Inspect model graphs, node connections, and tensor shapes |
| [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) | 25,474 | Reference for visualizing tiled attention and transfers between GPU memory levels. [FlashAttention paper](https://arxiv.org/abs/2205.14135) |
| [HarisIqbal88/PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) | 25,151 | Draw neural networks with LaTeX and TikZ |
| [dair-ai/ML-Visuals](https://github.com/dair-ai/ML-Visuals) | 17,470 | Reusable machine learning visuals for papers and talks |
| [facebookresearch/dinov2](https://github.com/facebookresearch/dinov2) | 13,657 | Reference for self-supervised vision models and feature visualizations |
| [jacobgil/pytorch-grad-cam](https://github.com/jacobgil/pytorch-grad-cam) | 13,027 | Produce attribution maps for qualitative comparison panels |
| [poloclub/transformer-explainer](https://github.com/poloclub/transformer-explainer) | 9,322 | Interactively inspect attention and token flow in a Transformer |
| [facebookresearch/DiT](https://github.com/facebookresearch/DiT) | 8,664 | Check patch embeddings, adaLN-Zero, and residual branches in DiT. [Paper](https://arxiv.org/abs/2212.09748) |
| [jessevig/bertviz](https://github.com/jessevig/bertviz) | 8,235 | Visualize Transformer attention at model, head, and neuron scale. [Paper](https://arxiv.org/abs/1906.05714) |
| [alexlenail/NN-SVG](https://github.com/alexlenail/NN-SVG) | 5,701 | Build and export neural network diagrams as SVG in the browser |
| [bbycroft/llm-viz](https://github.com/bbycroft/llm-viz) | 5,633 | Interactive GPT architecture and tensor visualization |
| [TransformerLensOrg/TransformerLens](https://github.com/TransformerLensOrg/TransformerLens) | 4,189 | Inspect Transformer activations and attention to ground mechanism figures. [Demos and documentation](https://github.com/TransformerLensOrg/TransformerLens#readme) |
| [szagoruyko/pytorchviz](https://github.com/szagoruyko/pytorchviz) | 3,502 | Visualize PyTorch autograd graphs |
| [gwding/draw_convnet](https://github.com/gwding/draw_convnet) | 2,870 | Draw convolutional network diagrams from scripts |
| [mert-kurttutan/torchview](https://github.com/mert-kurttutan/torchview) | 1,095 | Visualize PyTorch forward graphs with tensor shapes |

## Agent Figures and Workflows

Find composition references and check tool calls, roles, state, and feedback loops.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96,161 | Reference for coding agent, tools, and runtime topology. [Paper](https://arxiv.org/abs/2407.16741) |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,848 | Reference for software development roles and agent workflows |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 62,153 | Reference for agent roles, tasks, and orchestration |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 62,043 | Reference for collaboration and message routing across agents |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53,370 | Reference for RAG indexing, retrieval, and generation |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,677 | Reference for stateful agent graphs, branching, and loops |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | 39,627 | Reference for language model modules and optimization pipelines |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 32,175 | Reference for planning, subagent delegation, and context management diagrams. [Architecture and examples](https://github.com/langchain-ai/deepagents#readme) |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,498 | Reference for handoffs, tool calls, and traces |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30,947 | Reference for code-action agents, tool calling, and agent loops. [Documentation](https://huggingface.co/docs/smolagents/en/index) |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 21,022 | Reference for coding agent and tool-environment loops |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,155 | Reference for role-based multi-agent collaboration and messaging |
| [qwdwqfwq/topconf-paper-figure-gallery](https://github.com/qwdwqfwq/topconf-paper-figure-gallery) | 3,173 | Gallery of conference Figure 1 illustrations and teasers |

## Post-Training Methods and Systems

Use these implementations to trace data flow, rollouts, rewards, and policy updates.

| Repository | Stars | Use case |
| --- | ---: | --- |

| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 84,989 | Reference for efficient fine-tuning and reinforcement learning |
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76,683 | Reference for SFT and preference tuning workflows |
| [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | 43,498 | Reference for distributed training and ZeRO partitioning |
| [huggingface/open-r1](https://github.com/huggingface/open-r1) | 26,502 | Reproduction recipes for drawing reasoning model distillation, SFT, and GRPO workflows. [Training recipes](https://github.com/huggingface/open-r1#readme) |
| [verl-project/verl](https://github.com/verl-project/verl) | 24,652 | Reference for rollout and policy update topology. [HybridFlow paper](https://arxiv.org/abs/2409.19256) |
| [huggingface/peft](https://github.com/huggingface/peft) | 22,053 | Reference for LoRA and other parameter-efficient tuning methods. [Method guides](https://huggingface.co/docs/peft/index) |
| [huggingface/trl](https://github.com/huggingface/trl) | 20,068 | Reference for SFT, DPO, PPO, and GRPO |
| [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | 18,868 | Reference for data, tensor, and pipeline parallelism |
| [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) | 12,818 | Reference for fine-tuning configs, data recipes, and training stages |
| [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | 10,236 | Reference for distributed RLHF and rollout components |
| [meta-pytorch/torchtune](https://github.com/meta-pytorch/torchtune) | 5,840 | Reference for composing PyTorch post-training stages from recipes. [Training recipe walkthrough](https://meta-pytorch.org/torchtune/stable/deep_dives/recipe_deepdive.html) |
| [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) | 4,900 | Reference for video model training and inference |
| [allenai/open-instruct](https://github.com/allenai/open-instruct) | 3,978 | Reference for instruction tuning and post-training |
| [NVIDIA-NeMo/RL](https://github.com/NVIDIA-NeMo/RL) | 2,209 | Reference for distributed LLM post-training and RLHF |
| [PKU-Alignment/safe-rlhf](https://github.com/PKU-Alignment/safe-rlhf) | 1,630 | Reference for diagrams that distinguish reward and safety cost models in RLHF. [Safe RLHF paper](https://arxiv.org/abs/2310.12773) |

## Editable Diagrams and Vector Tools

Keep the native source so you can move blocks, rewire arrows, and adjust typography.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 137,900 | Edit individual objects and save native .excalidraw files |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | 91,626 | Define flowcharts, sequence diagrams, and state graphs as text |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | 51,942 | Programmable canvas with editable diagram objects |
| [manimcommunity/manim](https://github.com/manimcommunity/manim) | 44,737 | Create animated explanations and still frames from code |
| [mingrammer/diagrams](https://github.com/mingrammer/diagrams) | 42,863 | Define system components and service topology in Python |
| [xyflow/xyflow](https://github.com/xyflow/xyflow) | 39,468 | Build interactive node-and-edge system diagrams in React or Svelte. [React Flow examples](https://reactflow.dev/examples) |
| [d2lang/d2](https://github.com/d2lang/d2) | 26,292 | Define system diagrams as text and export SVG |
| [plantuml/plantuml](https://github.com/plantuml/plantuml) | 13,488 | Write component, activity, and sequence diagrams as text |
| [antvis/G6](https://github.com/antvis/G6) | 12,438 | Build interactive graphs for multi-agent connections, dependencies, and system topology. [Official examples](https://g6.antv.antgroup.com/en/examples) |
| [vega/vega](https://github.com/vega/vega) | 12,085 | Define data-driven graphics in JSON and render SVG |
| [jgraph/drawio](https://github.com/jgraph/drawio) | 10,014 | Edit shapes and connectors in native .drawio files |
| [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS) | 6,496 | Generate native PowerPoint shapes and text from code |
| [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp) | 6,026 | Create and edit draw.io diagrams via MCP |
| [yuzutech/kroki](https://github.com/yuzutech/kroki) | 4,443 | Render text-based diagrams such as Graphviz, D2, and PlantUML from a common API. [Supported formats and examples](https://kroki.io/) |
| [kieler/elkjs](https://github.com/kieler/elkjs) | 2,964 | Lay out directed and hierarchical graphs in JavaScript, including routed edges. [Layered layout reference](https://eclipse.dev/elk/reference/algorithms/org-eclipse-elk-layered.html) |
| [cetz-package/cetz](https://github.com/cetz-package/cetz) | 1,901 | Define scientific diagrams in editable Typst source. [Upstream gallery](https://github.com/cetz-package/cetz#examples) |
| [xflr6/graphviz](https://github.com/xflr6/graphviz) | 1,820 | Write editable DOT graphs in Python and render model, dependency, or workflow diagrams to SVG. [Python examples and formats](https://graphviz.readthedocs.io/en/stable/manual.html) |
| [pgf-tikz/pgf](https://github.com/pgf-tikz/pgf) | 1,382 | Maintain TikZ source and compile vector figures with LaTeX |

## Results Plots and Figure Reproduction

Tools and examples for ablations, learning curves, error bars, and qualitative comparisons.

| Repository | Stars | Use case |
| --- | ---: | --- |

| [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 23,615 | Create ablations, learning curves, and multi-panel figures in PDF or SVG |
| [bokeh/bokeh](https://github.com/bokeh/bokeh) | 20,512 | Build interactive linked plots in Python for exploring time series, embeddings, and experimental results. [Example gallery](https://docs.bokeh.org/en/latest/docs/gallery.html) |
| [plotly/plotly.py](https://github.com/plotly/plotly.py) | 18,998 | Explore results interactively and export static plots with Kaleido |
| [mwaskom/seaborn](https://github.com/mwaskom/seaborn) | 14,160 | Plot distributions, group comparisons, and confidence intervals |
| [rougier/scientific-visualization-book](https://github.com/rougier/scientific-visualization-book) | 11,784 | Scientific visualization book with reproducible examples |
| [vega/altair](https://github.com/vega/altair) | 10,542 | Compose statistical, layered, and faceted figures in Python. [Example gallery](https://altair-viz.github.io/gallery/) |
| [garrettj403/SciencePlots](https://github.com/garrettj403/SciencePlots) | 9,496 | Matplotlib styles for scientific figures |
| [tidyverse/ggplot2](https://github.com/tidyverse/ggplot2) | 7,047 | Create publication plots with a grammar of graphics |
| [PlotJuggler/PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) | 6,412 | Inspect and compare recorded time series for robotics and other experiments. [Demo and documentation](https://github.com/PlotJuggler/PlotJuggler#readme) |
| [pyvista/pyvista](https://github.com/pyvista/pyvista) | 3,933 | Visualize meshes, volumetric data, and 3D results |
| [holoviz/datashader](https://github.com/holoviz/datashader) | 3,577 | Visualize large point datasets and distributions |
| [rougier/matplotlib-tutorial](https://github.com/rougier/matplotlib-tutorial) | 3,182 | Matplotlib examples for layout, styling, and plot elements |
| [holoviz/holoviews](https://github.com/holoviz/holoviews) | 2,927 | Compose and explore linked statistical and scientific views declaratively in Python. [Example gallery](https://holoviews.org/gallery/index.html) |
| [thomasp85/patchwork](https://github.com/thomasp85/patchwork) | 2,624 | Combine ggplot2 figures into labeled panels with aligned axes and shared legends. [Layout guide](https://patchwork.data-imaginist.com/articles/guides/layout.html) |
| [jokergoo/ComplexHeatmap](https://github.com/jokergoo/ComplexHeatmap) | 1,566 | Compose annotated heatmaps for model comparisons, ablations, and other matrix results in R. [Reference book and examples](https://jokergoo.github.io/ComplexHeatmap-reference/book/) |

## Figure Generation Research and Benchmarks

Research repositories for diagram generation, chart understanding, and vectorization.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,677 | SVG generation research for vector graphics. [CVPR paper and source examples](https://github.com/joanrod/star-vector#readme) |
| [alexandre01/deepsvg](https://github.com/alexandre01/deepsvg) | 1,169 | NeurIPS work on generating, interpolating, and animating vector graphics from SVG data. [DeepSVG paper](https://arxiv.org/abs/2007.11301) |

## Contribute

Open a pull request with the repository link, its figure use case, and an upstream paper, documentation page, or example readers can check. Ranked submissions should have at least 1,000 GitHub Stars. For skills, include the supported agents, API requirements, and native output format when documented. For a hands-on comparison, include the input, original output, editable source, tool version, and date.
