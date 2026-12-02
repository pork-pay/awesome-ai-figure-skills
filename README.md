# Follow Along, Stay on Track

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

**Awesome AI Figure Skills** helps you find the right tools for architecture diagrams, agent workflows, post-training figures, and reproducible plots.

[![GitHub stars](https://img.shields.io/github/stars/pork-pay/awesome-ai-figure-skills?style=flat)](https://github.com/pork-pay/awesome-ai-figure-skills/stargazers)
[![Daily Stars refresh](https://github.com/pork-pay/awesome-ai-figure-skills/actions/workflows/stars.yml/badge.svg)](https://github.com/pork-pay/awesome-ai-figure-skills/actions/workflows/stars.yml)

[![Figure skill showcase cycling through FlashAttention, Agent + MCP, and LoRA examples](assets/figures/skill-showcase.gif)](#figure-gallery)

[Figure gallery](#figure-gallery) · [Start here](#start-here) · [Full catalog](#figure-skills-and-generators) · [Contribute](#contribute)

<!-- stars:start -->
## 🏆 Category Leaders

**Most stars in this catalog** · [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) · **136,751 ★**

| Category | #1 Repository | Stars | Full ranking |
| --- | --- | ---: | --- |
| Editable Diagrams and Vector Tools | [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 136,751 | [View all →](#editable-diagrams-and-vector-tools) |
| Post-Training Methods and Systems | [vllm-project/vllm](https://github.com/vllm-project/vllm) | 98,032 | [View all →](#post-training-methods-and-systems) |
| Agent Figures and Workflows | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94,745 | [View all →](#agent-figures-and-workflows) |
| Figure Skills and Generators | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 59,268 | [View all →](#figure-skills-and-generators) |
| Results Plots and Figure Reproduction | [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) | 55,212 | [View all →](#results-plots-and-figure-reproduction) |
| Neural Network Diagrams | [huggingface/diffusers](https://github.com/huggingface/diffusers) | 34,998 | [View all →](#neural-network-diagrams) |
| Figure Generation Research and Benchmarks | [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,659 | [View all →](#figure-generation-research-and-benchmarks) |

Updated 2026-12-02 (UTC+8)

<!-- stars:end -->

## Figure gallery

<p align="center">
  <a href="assets/figures/flash-attention.png"><img src="assets/figures/flash-attention.png" width="31%" alt="FlashAttention diagram with memory hierarchy, tiling, and fused operations"></a>
  <a href="assets/figures/agent-mcp-stack.png"><img src="assets/figures/agent-mcp-stack.png" width="31%" alt="Agent and MCP stack with tool calls routed to three services"></a>
  <a href="assets/figures/lora.png"><img src="assets/figures/lora.png" width="31%" alt="LoRA training with low-rank factors alongside pretrained weights, followed by merged weights"></a>
</p>

OpenTikZ examples with editable TikZ sources · [FlashAttention](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/examples/flash-attention) · [Agent + MCP](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/templates/agent-mcp-stack) · [LoRA](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/examples/lora) · [Credits](assets/figures/CREDITS.md)

## Start here

| If you need… | Try… | What you can edit |
| --- | --- | --- |
| A LaTeX-native architecture or training figure | [OpenTikZ](https://github.com/opentikz/opentikz) | Standalone TikZ source, templates, and icons |
| A figure with draggable modules and connectors | [Research Draw.io Skill](https://github.com/QIANJINYDX/research-drawio-skill) or [Codex Paper Figure](https://github.com/pengqianhan/codex-paper-figure-skill) | Native draw.io; Research Draw.io also documents a direct drawing route |
| A figure collaborators can edit in PowerPoint | [paper-to-figures](https://github.com/lancorrect/paper-to-figures) | PowerPoint shapes and labels |
| Help choosing a structure from a method section | [CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure) | Figure brief and composition guidance |
| A reference-guided visual draft | [PaperVizAgent](https://github.com/google-research/papervizagent) | Image drafts and a reference-driven generation workflow |
| Results plots backed by your data | [paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) and [Matplotlib](https://github.com/matplotlib/matplotlib) | Plotting code, axes, and labels |

These picks are based on documented workflows and output formats. Category leaders are ranked by repository Stars and include implementation references. The directory welcomes tools with reproducible examples and side-by-side runs.

GitHub Actions refreshes the rankings daily at 01:23 UTC. Check upstream for installation requirements and native output formats.

## Figure Skills and Generators

Installable skills, paper-to-figure systems, and related indexes.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 59,268 | Scientific schematics skill for raster drafts and a scientific visualization skill for code-based plots |
| [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | 7,721 | Original paper and author updates. See PaperVizAgent for the official implementation. |
| [Haojae/scipilot-figure-skill](https://github.com/Haojae/scipilot-figure-skill) | 2,950 | Scientific figure skill for Claude Code |
| [OpenDCAI/Paper2Any](https://github.com/OpenDCAI/Paper2Any) | 2,833 | Generate editable research figures and technical roadmaps from papers |
| [llmsresearch/paperbanana](https://github.com/llmsresearch/paperbanana) | 2,514 | Community PaperBanana implementation with CLI, MCP, and Claude Code skills |
| [ResearAI/AutoFigure](https://github.com/ResearAI/AutoFigure) | 1,968 | Generate illustrations from scientific text |
| [yejy53/Editable-Design](https://github.com/yejy53/Editable-Design) | 1,286 | Reference-driven editable design workflow |
| [Trae1ounG/paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) | 1,005 | Recreate paper figures and plots from conference examples |
| [google-research/papervizagent](https://github.com/google-research/papervizagent) | 609 | Official PaperBanana implementation for reference-guided diagrams and plots |
| [kael-odin/awesome-academic-research-skills](https://github.com/kael-odin/awesome-academic-research-skills) | 300 | Chinese-language research skill index covering plotting tools |
| [Deepshare-Official/CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure) | 290 | Select a figure structure from the paper’s contribution and guide composition |
| [opentikz/opentikz](https://github.com/opentikz/opentikz) | 251 | Editable TikZ templates and icons with a Claude Code skill and documented Codex workflow |
| [QIANJINYDX/research-drawio-skill](https://github.com/QIANJINYDX/research-drawio-skill) | 57 | Codex skills for direct drawing or reference-led reconstruction in native draw.io |
| [qhy991/Scientific-Figure-Design](https://github.com/qhy991/Scientific-Figure-Design) | 51 | Create editable draw.io sources and publication exports |
| [plbbl/academic-diagram-skill](https://github.com/plbbl/academic-diagram-skill) | 35 | Academic diagram skill with attributed figure references |
| [pengqianhan/codex-paper-figure-skill](https://github.com/pengqianhan/codex-paper-figure-skill) | 34 | Codex workflow for editable draw.io paper figures |
| [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills) | 27 | Research skill index with dedicated diagram and plotting sections |
| [efradeca/freepaperbanana](https://github.com/efradeca/freepaperbanana) | 24 | Community PaperBanana implementation with iterative refinement |
| [Krisocer/FigureWeave](https://github.com/Krisocer/FigureWeave) | 22 | Reconstruct SVG figures from method descriptions |
| [fengmo11/awesome-paper-research-skills](https://github.com/fengmo11/awesome-paper-research-skills) | 15 | Research skill and repository index organized by workflow |
| [JeonSeongHu/paper-to-figma](https://github.com/JeonSeongHu/paper-to-figma) | 7 | Turn paper drafts into editable Figma figures |
| [guangzhaoli/image2editable](https://github.com/guangzhaoli/image2editable) | 4 | Reconstruct figures from images and papers in editable SVG or PowerPoint |
| [javidmardanov/paper-banana-skill](https://github.com/javidmardanov/paper-banana-skill) | 3 | Generate illustrations from methods and statistical plots from code |
| [lancorrect/paper-to-figures](https://github.com/lancorrect/paper-to-figures) | 3 | Generate native PowerPoint shapes with Codex or Claude Code |
| [lilingm963/scifig-ai-scientific-figure-skill](https://github.com/lilingm963/scifig-ai-scientific-figure-skill) | 3 | Turn methods and figure briefs into diagrams with the agent’s available image tool |
| [Mishrakshitij/paper-figure-creation-skill](https://github.com/Mishrakshitij/paper-figure-creation-skill) | 3 | Agent skill for paper architecture diagrams and results plots |
| [yss-off/research-figure-kit](https://github.com/yss-off/research-figure-kit) | 3 | Codex plugin for draw.io academic diagrams, editable source, and scientific visualization |
| [lifugithub/autofigure-edit](https://github.com/lifugithub/autofigure-edit) | 0 | Generate editable SVG from methods and refine it in a browser editor |

## Neural Network Diagrams

Draw architectures and cross-check model operators, tensor shapes, and connections.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | 34,998 | Reference for denoising, schedulers, and conditioning in diffusion models |
| [openai/CLIP](https://github.com/openai/CLIP) | 34,690 | Reference for dual-tower image-text encoders and contrastive learning |
| [lutzroeder/netron](https://github.com/lutzroeder/netron) | 33,754 | Inspect model graphs, node connections, and tensor shapes |
| [HarisIqbal88/PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) | 25,125 | Draw neural networks with LaTeX and TikZ |
| [dair-ai/ML-Visuals](https://github.com/dair-ai/ML-Visuals) | 17,467 | Reusable machine learning visuals for papers and talks |
| [facebookresearch/dinov2](https://github.com/facebookresearch/dinov2) | 13,586 | Reference for self-supervised vision models and feature visualizations |
| [jacobgil/pytorch-grad-cam](https://github.com/jacobgil/pytorch-grad-cam) | 13,023 | Produce attribution maps for qualitative comparison panels |
| [poloclub/transformer-explainer](https://github.com/poloclub/transformer-explainer) | 9,248 | Interactively inspect attention and token flow in a Transformer |
| [facebookresearch/DiT](https://github.com/facebookresearch/DiT) | 8,665 | Reference for DiT blocks, adaLN-Zero, and residual paths |
| [alexlenail/NN-SVG](https://github.com/alexlenail/NN-SVG) | 5,704 | Build and export neural network diagrams as SVG in the browser |
| [bbycroft/llm-viz](https://github.com/bbycroft/llm-viz) | 5,606 | Interactive GPT architecture and tensor visualization |
| [szagoruyko/pytorchviz](https://github.com/szagoruyko/pytorchviz) | 3,503 | Visualize PyTorch autograd graphs |
| [gwding/draw_convnet](https://github.com/gwding/draw_convnet) | 2,868 | Draw convolutional network diagrams from scripts |
| [mert-kurttutan/torchview](https://github.com/mert-kurttutan/torchview) | 1,094 | Visualize PyTorch forward graphs with tensor shapes |
| [paulgavrikov/visualkeras](https://github.com/paulgavrikov/visualkeras) | 663 | Visualize Keras layers and branches using Python |
| [fraserlove/nntikz](https://github.com/fraserlove/nntikz) | 102 | Editable TikZ diagrams for neural nets, attention, and Transformers |
| [HaozheZhang6/archscope](https://github.com/HaozheZhang6/archscope) | 4 | Draw hierarchical model and training diagrams from code |

## Agent Figures and Workflows

Find composition references and check tool calls, roles, state, and feedback loops.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94,745 | Reference for software agents interacting with execution environments |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,553 | Reference for software development roles and agent workflows |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,966 | Reference for collaboration and message routing across agents |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,431 | Reference for agent roles, tasks, and orchestration |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53,106 | Reference for RAG indexing, retrieval, and generation |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 45,706 | Reference for stateful agent graphs, branching, and loops |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | 39,344 | Reference for language model modules and optimization pipelines |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 30,982 | Reference for handoffs, tool calls, and traces |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 20,910 | Reference for coding agent and tool-environment loops |
| [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) | 19,323 | Reference for retrieval, reranking, and semantic matching |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,088 | Reference for role-based multi-agent collaboration and messaging |
| [qwdwqfwq/topconf-paper-figure-gallery](https://github.com/qwdwqfwq/topconf-paper-figure-gallery) | 2,583 | Gallery of conference Figure 1 illustrations and teasers |
| [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery) | 189 | Reference gallery for agent paper figures |

## Post-Training Methods and Systems

Use these implementations to trace data flow, rollouts, rewards, and policy updates.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 98,032 | Reference for inference scheduling and KV caching |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 80,633 | Reference for efficient fine-tuning and reinforcement learning |
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76,356 | Reference for SFT and preference tuning workflows |
| [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | 43,384 | Reference for distributed training and ZeRO partitioning |
| [verl-project/verl](https://github.com/verl-project/verl) | 24,435 | Reference for RL rollout and policy update topology |
| [huggingface/peft](https://github.com/huggingface/peft) | 21,940 | Reference for LoRA and parameter-efficient fine-tuning |
| [huggingface/trl](https://github.com/huggingface/trl) | 19,888 | Reference for SFT, DPO, PPO, and GRPO |
| [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | 18,609 | Reference for data, tensor, and pipeline parallelism |
| [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) | 12,763 | Reference for fine-tuning configs, data recipes, and training stages |
| [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | 10,195 | Reference for distributed RLHF and rollout components |
| [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) | 4,867 | Reference for video model training and inference |
| [allenai/open-instruct](https://github.com/allenai/open-instruct) | 3,955 | Reference for instruction tuning and post-training |
| [NVIDIA-NeMo/RL](https://github.com/NVIDIA-NeMo/RL) | 2,175 | Reference for distributed LLM post-training and RLHF |
| [jannerm/ddpo](https://github.com/jannerm/ddpo) | 580 | Reference for diffusion policy optimization and sampling trajectories |

## Editable Diagrams and Vector Tools

Keep the native source so you can move blocks, rewire arrows, and adjust typography.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 136,751 | Edit individual objects and save native .excalidraw files |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | 91,326 | Define flowcharts, sequence diagrams, and state graphs as text |
| [typst/typst](https://github.com/typst/typst) | 57,631 | Typesetting and programmable vector graphics for papers |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | 51,701 | Programmable canvas with editable diagram objects |
| [manimcommunity/manim](https://github.com/manimcommunity/manim) | 43,225 | Create animated explanations and still frames from code |
| [mingrammer/diagrams](https://github.com/mingrammer/diagrams) | 42,840 | Define system components and service topology in Python |
| [d2lang/d2](https://github.com/d2lang/d2) | 26,011 | Define system diagrams as text and export SVG |
| [plantuml/plantuml](https://github.com/plantuml/plantuml) | 13,460 | Write component, activity, and sequence diagrams as text |
| [vega/vega](https://github.com/vega/vega) | 12,061 | Define data-driven graphics in JSON and render SVG |
| [jgraph/drawio](https://github.com/jgraph/drawio) | 9,703 | Edit shapes and connectors in native .drawio files |
| [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS) | 6,437 | Generate native PowerPoint shapes and text from code |
| [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp) | 5,935 | Create and edit draw.io diagrams via MCP |
| [pgf-tikz/pgf](https://github.com/pgf-tikz/pgf) | 1,380 | Maintain TikZ source and compile vector figures with LaTeX |

## Results Plots and Figure Reproduction

Tools and examples for ablations, learning curves, error bars, and qualitative comparisons.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) | 55,212 | Reference for segmentation masks and qualitative panels |
| [huggingface/lerobot](https://github.com/huggingface/lerobot) | 29,206 | Reference for robot trajectory and policy training visualizations |
| [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 23,585 | Create ablations, learning curves, and multi-panel figures in PDF or SVG |
| [plotly/plotly.py](https://github.com/plotly/plotly.py) | 18,960 | Explore results interactively and export static plots with Kaleido |
| [mwaskom/seaborn](https://github.com/mwaskom/seaborn) | 14,131 | Plot distributions, group comparisons, and confidence intervals |
| [rougier/scientific-visualization-book](https://github.com/rougier/scientific-visualization-book) | 11,744 | Scientific visualization book with reproducible examples |
| [garrettj403/SciencePlots](https://github.com/garrettj403/SciencePlots) | 9,452 | Matplotlib styles for scientific figures |
| [tidyverse/ggplot2](https://github.com/tidyverse/ggplot2) | 7,031 | Create publication plots with a grammar of graphics |
| [pyvista/pyvista](https://github.com/pyvista/pyvista) | 3,890 | Visualize meshes, volumetric data, and 3D results |
| [holoviz/datashader](https://github.com/holoviz/datashader) | 3,574 | Visualize large point datasets and distributions |
| [rougier/matplotlib-tutorial](https://github.com/rougier/matplotlib-tutorial) | 3,181 | Matplotlib examples for layout, styling, and plot elements |

## Figure Generation Research and Benchmarks

Research repositories for diagram generation, chart understanding, and vectorization.

| Repository | Stars | Use case |
| --- | ---: | --- |
| [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,659 | Generate SVG code from images |

## Contribute

Open a pull request with the repository link, the type of figure it helps create, and a short description. For skills, include the supported agents, API requirements, and native output format when documented. For a hands-on comparison, include the input, original output, editable source, tool version, and date.
