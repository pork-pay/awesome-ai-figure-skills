# 点关注，不迷路

[English](README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

**Awesome AI Figure Skills** 收录 AI 论文画图工具，覆盖网络架构、Agent 工作流、后训练流程和可复现的结果图。

![绘图 Skill 动图，依次展示 FlashAttention、Agent + MCP 和 LoRA](assets/figures/skill-showcase.gif)

[完整目录](#绘图技能与生成工具) · [贡献指南](#贡献指南)

<!-- stars:start -->
## 🏆 分类榜首

**收录仓库总榜第一** · [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) · **138,035 ★**

| 分类 | 第一名仓库 | Stars | 完整排名 |
| --- | --- | ---: | --- |
| 可编辑图与矢量工具 | [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 138,035 | [查看全部 →](#可编辑图与矢量工具) |
| Agent 论文图与工作流 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96,320 | [查看全部 →](#agent-论文图与工作流) |
| 后训练方法与系统 | [unslothai/unsloth](https://github.com/unslothai/unsloth) | 85,145 | [查看全部 →](#后训练方法与系统) |
| 绘图技能与生成工具 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 83,964 | [查看全部 →](#绘图技能与生成工具) |
| 神经网络架构图 | [openai/CLIP](https://github.com/openai/CLIP) | 34,754 | [查看全部 →](#神经网络架构图) |
| 结果图与图表复现 | [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 23,579 | [查看全部 →](#结果图与图表复现) |
| 图形生成研究与基准 | [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,676 | [查看全部 →](#图形生成研究与基准) |

更新时间 2026-12-25 (UTC+8)

<!-- stars:end -->

## 示例图

<p align="center">
  <a href="assets/figures/flash-attention.png"><img src="assets/figures/flash-attention.png" width="31%" alt="FlashAttention"></a>
  <a href="assets/figures/agent-mcp-stack.png"><img src="assets/figures/agent-mcp-stack.png" width="31%" alt="Agent + MCP"></a>
  <a href="assets/figures/lora.png"><img src="assets/figures/lora.png" width="31%" alt="LoRA"></a>
</p>

OpenTikZ 示例与可编辑 TikZ 源文件 · [FlashAttention](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/examples/flash-attention) · [Agent + MCP](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/templates/agent-mcp-stack) · [LoRA](https://github.com/opentikz/opentikz/tree/359befbf8e8af7ce08e7e387b2c2a198e0ca735d/examples/lora) · [图片来源与许可](assets/figures/CREDITS.md)

## 按需求选工具

- [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) · 用 TikZ 和 LaTeX 绘制可编辑的神经网络架构图。
- [Next AI Draw.io](https://github.com/DayuanJiang/next-ai-draw-io) · 通过对话创建和修改原生 draw.io 文件，可继续移动模块和调整连线。
- [Paper2Any](https://github.com/OpenDCAI/Paper2Any) · 从论文生成可编辑的 PowerPoint 幻灯片和研究示意图。
- [Diagram Design](https://github.com/cathrynlavery/diagram-design) · 生成自包含的 HTML 和 SVG，适合概念图与系统架构图。
- [PaperBanana](https://github.com/llmsresearch/paperbanana) · 根据方法描述和参考图生成视觉草稿。
- [Nature Figure](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/README.md) · 用 Python 或 R 制作、审查和导出多面板论文图。
- [paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) · 用可复现的绘图代码制作统计图和结果图。

上榜项目在审核时至少有 1,000 个 GitHub Stars，并提供与论文画图有关的上游文档、论文或示例。Stars 每日更新。

<!-- catalog:start -->
## 绘图技能与生成工具

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 83,964 | 用独立的 HTML 和 SVG 文件绘制系统架构、流程与概念图。[官方图库](https://cathrynlavery.github.io/diagram-design/) |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,676 | 生成科研示意图草稿，也可用代码绘制统计图。[示意图指南](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/docs/skill-guides/scientific-schematics.md) |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,212 | 在 Python 或 R 中制作和检查论文图，支持多面板布局与矢量导出。[绘图技能指南](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/README.md) |
| [DayuanJiang/next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io) | 37,701 | 通过对话或 MCP 创建和修改原生 draw.io 文件。[演示与安装](https://github.com/DayuanJiang/next-ai-draw-io#readme) |
| [yizhiyanhua-ai/fireworks-tech-graph](https://github.com/yizhiyanhua-ai/fireworks-tech-graph) | 12,247 | 从文字生成技术架构与 Agent 工作流图，支持 SVG 和 PNG。[示例与安装](https://github.com/yizhiyanhua-ai/fireworks-tech-graph#readme) |
| [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | 11,486 | 将描述或代码转换为可编辑的 draw.io 架构图，并校验图的结构。[示例与导出](https://github.com/Agents365-ai/drawio-skill#readme) |
| [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | 8,133 | 原论文项目入口与作者更新，官方实现见 PaperVizAgent。[论文](https://arxiv.org/abs/2601.23265) · [官方实现](https://github.com/google-research/papervizagent) |
| [Haojae/scipilot-figure-skill](https://github.com/Haojae/scipilot-figure-skill) | 3,204 | Claude Code 科研配图 Skill。[示例与安装](https://github.com/Haojae/scipilot-figure-skill#readme) |
| [OpenDCAI/Paper2Any](https://github.com/OpenDCAI/Paper2Any) | 2,833 | 从论文生成可编辑科研配图与技术路线图。[演示与导出格式](https://github.com/OpenDCAI/Paper2Any#readme) |
| [yctimlin/mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw) | 2,780 | 通过 Agent 在实时画布上绘制和修改可编辑的 Excalidraw 图。[安装与示例](https://github.com/yctimlin/mcp_excalidraw#readme) |
| [llmsresearch/paperbanana](https://github.com/llmsresearch/paperbanana) | 2,547 | PaperBanana 社区实现，提供 CLI、MCP 和 Claude Code Skills |
| [ResearAI/AutoFigure](https://github.com/ResearAI/AutoFigure) | 1,982 | 从科学文本生成研究插图 |
| [yejy53/Editable-Design](https://github.com/yejy53/Editable-Design) | 1,249 | 参考图驱动的可编辑设计工作流 |
| [Trae1ounG/paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) | 1,069 | 顶会论文图表复现与科研绘图 Skill |

## 神经网络架构图

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [openai/CLIP](https://github.com/openai/CLIP) | 34,754 | 双塔图文编码与对比学习示意的源项目。[ICML 论文](https://proceedings.mlr.press/v139/radford21a.html) |
| [lutzroeder/netron](https://github.com/lutzroeder/netron) | 33,818 | 从真实模型文件检查节点、连接和张量形状 |
| [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) | 25,474 | 用于核对分块注意力和 GPU 不同层级间的数据传输。[FlashAttention 论文](https://arxiv.org/abs/2205.14135) |
| [HarisIqbal88/PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) | 25,152 | 用 LaTeX/TikZ 源文件绘制 CNN 等网络结构 |
| [dair-ai/ML-Visuals](https://github.com/dair-ai/ML-Visuals) | 17,473 | 机器学习论文和演示可复用的可视化素材 |
| [facebookresearch/dinov2](https://github.com/facebookresearch/dinov2) | 13,659 | 自监督视觉模型和特征可视化参考 |
| [jacobgil/pytorch-grad-cam](https://github.com/jacobgil/pytorch-grad-cam) | 13,030 | 生成模型归因与注意区域示意，可作为定性图素材 |
| [poloclub/transformer-explainer](https://github.com/poloclub/transformer-explainer) | 9,328 | 交互式 Transformer 机制参考，可核对注意力和 token 流 |
| [facebookresearch/DiT](https://github.com/facebookresearch/DiT) | 8,664 | DiT 结构参考，可核对 adaLN-Zero 和残差分支。[论文](https://arxiv.org/abs/2212.09748) |
| [jessevig/bertviz](https://github.com/jessevig/bertviz) | 8,236 | 从模型、注意力头和神经元三个层级可视化 Transformer 注意力。[论文](https://arxiv.org/abs/1906.05714) |
| [alexlenail/NN-SVG](https://github.com/alexlenail/NN-SVG) | 5,702 | 在浏览器中制作并导出网络架构 SVG |
| [bbycroft/llm-viz](https://github.com/bbycroft/llm-viz) | 5,634 | 交互式 GPT 结构与张量计算可视化 |
| [TransformerLensOrg/TransformerLens](https://github.com/TransformerLensOrg/TransformerLens) | 4,196 | 检查 Transformer 激活值和注意力，方便核对机制图。[演示与文档](https://github.com/TransformerLensOrg/TransformerLens#readme) |
| [szagoruyko/pytorchviz](https://github.com/szagoruyko/pytorchviz) | 3,502 | 可视化 PyTorch 自动求导计算图 |
| [gwding/draw_convnet](https://github.com/gwding/draw_convnet) | 2,870 | 以脚本生成卷积网络结构图 |
| [mert-kurttutan/torchview](https://github.com/mert-kurttutan/torchview) | 1,096 | 将 PyTorch 前向计算转为带形状的结构图 |

## Agent 论文图与工作流

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96,320 | 软件 Agent 与执行环境交互的系统参考。[论文](https://arxiv.org/abs/2407.16741) |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,858 | 软件开发角色分工与工作流参考 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 62,235 | 多 Agent 角色、任务和编排参考 |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 62,036 | 多 Agent 协作和消息路由参考 |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53,381 | RAG 数据索引、检索和生成流程参考 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,775 | 有状态 Agent 图、分支和循环工作流参考 |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | 39,654 | 语言模型模块与优化管线参考 |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 32,237 | 参考规划、子 Agent 分工和上下文管理流程。[架构与示例](https://github.com/langchain-ai/deepagents#readme) |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,551 | Agent 交接、工具调用与运行轨迹参考 |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30,973 | 参考代码执行、工具调用和 Agent 循环。[官方文档](https://huggingface.co/docs/smolagents/en/index) |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 21,028 | 代码 Agent 与工具环境循环参考 |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,163 | 多 Agent 角色协作与通信参考 |
| [qwdwqfwq/topconf-paper-figure-gallery](https://github.com/qwdwqfwq/topconf-paper-figure-gallery) | 3,295 | 顶会 Figure 1 与 teaser 参考图库 |

## 后训练方法与系统

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 85,145 | 高效微调和强化学习训练流程参考 |
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76,704 | SFT、偏好优化与模型微调流程参考 |
| [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | 43,507 | 分布式训练与 ZeRO 切分示意参考 |
| [huggingface/open-r1](https://github.com/huggingface/open-r1) | 26,499 | 通过开放复现配方核对推理模型的蒸馏、SFT 和 GRPO 流程。[训练配方](https://github.com/huggingface/open-r1#readme) |
| [verl-project/verl](https://github.com/verl-project/verl) | 24,665 | RL 后训练的采样与更新拓扑参考。[HybridFlow 论文](https://arxiv.org/abs/2409.19256) |
| [huggingface/peft](https://github.com/huggingface/peft) | 22,063 | LoRA 等参数高效微调模块参考。[方法指南](https://huggingface.co/docs/peft/index) |
| [huggingface/trl](https://github.com/huggingface/trl) | 20,084 | SFT、DPO、PPO、GRPO 等训练方法参考 |
| [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | 18,885 | 数据、张量与流水线并行拓扑参考 |
| [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) | 12,824 | 微调配置、数据配方和训练流程参考 |
| [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | 10,242 | 分布式 RLHF、推理采样和训练组件参考 |
| [meta-pytorch/torchtune](https://github.com/meta-pytorch/torchtune) | 5,841 | 用 PyTorch 训练配方作为后训练流程图的参考。[训练配方说明](https://meta-pytorch.org/torchtune/stable/deep_dives/recipe_deepdive.html) |
| [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) | 4,904 | 视频生成训练与推理方法参考 |
| [allenai/open-instruct](https://github.com/allenai/open-instruct) | 3,980 | 开源语言模型指令微调和后训练流程参考 |
| [NVIDIA-NeMo/RL](https://github.com/NVIDIA-NeMo/RL) | 2,214 | 分布式 LLM 后训练与 RLHF 算法实现参考 |
| [PKU-Alignment/safe-rlhf](https://github.com/PKU-Alignment/safe-rlhf) | 1,631 | 参考 RLHF 中独立的奖励模型与安全成本模型，适合绘制约束训练流程。[Safe RLHF 论文](https://arxiv.org/abs/2310.12773) |

## 可编辑图与矢量工具

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 138,035 | 支持逐对象编辑和 .excalidraw 源文件 |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | 91,634 | 文本定义流程、时序和状态图，可导出 SVG |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | 51,957 | 可编程画布和独立图元编辑 |
| [manimcommunity/manim](https://github.com/manimcommunity/manim) | 44,865 | 用代码生成机制演示、动画与静态帧 |
| [mingrammer/diagrams](https://github.com/mingrammer/diagrams) | 42,868 | Python 定义系统架构图，适合组件和服务拓扑 |
| [xyflow/xyflow](https://github.com/xyflow/xyflow) | 39,489 | 用 React 或 Svelte 构建交互式节点与连线图。[React Flow 示例](https://reactflow.dev/examples) |
| [d2lang/d2](https://github.com/d2lang/d2) | 26,307 | 文本定义系统图并导出 SVG |
| [plantuml/plantuml](https://github.com/plantuml/plantuml) | 13,490 | 用文本绘制组件、活动和时序图 |
| [antvis/G6](https://github.com/antvis/G6) | 12,440 | 制作可交互的多 Agent 关系图、依赖图与系统拓扑图。[官方示例](https://g6.antv.antgroup.com/en/examples) |
| [vega/vega](https://github.com/vega/vega) | 12,086 | 以 JSON 维护数据驱动图形，可渲染为 SVG |
| [jgraph/drawio](https://github.com/jgraph/drawio) | 10,030 | 图形化编辑模块、箭头，保存为 .drawio |
| [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS) | 6,500 | 以代码生成原生 PowerPoint 形状和文字 |
| [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp) | 6,034 | 将流程图生成和编辑接入 MCP |
| [yuzutech/kroki](https://github.com/yuzutech/kroki) | 4,444 | 通过统一接口渲染 Graphviz、D2 和 PlantUML 等文本制图源文件。[支持格式与示例](https://kroki.io/) |
| [kieler/elkjs](https://github.com/kieler/elkjs) | 2,966 | 用 JavaScript 对有向图和分层图自动排版，并规划连线路径。[分层布局文档](https://eclipse.dev/elk/reference/algorithms/org-eclipse-elk-layered.html) |
| [cetz-package/cetz](https://github.com/cetz-package/cetz) | 1,904 | 用可编辑的 Typst 源文件绘制科研图。[官方图库](https://github.com/cetz-package/cetz#examples) |
| [xflr6/graphviz](https://github.com/xflr6/graphviz) | 1,820 | 在 Python 中生成可编辑的 DOT，渲染模型、依赖和工作流图为 SVG。[Python 示例与格式](https://graphviz.readthedocs.io/en/stable/manual.html) |
| [pgf-tikz/pgf](https://github.com/pgf-tikz/pgf) | 1,382 | 直接维护 TikZ 源文件，在 LaTeX 中编译矢量图 |

## 结果图与图表复现

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 23,579 | 消融、学习曲线和多面板统计图，可导出 PDF/SVG |
| [bokeh/bokeh](https://github.com/bokeh/bokeh) | 20,515 | 用 Python 制作联动交互图，探索时间序列、嵌入和实验结果。[示例图库](https://docs.bokeh.org/en/latest/docs/gallery.html) |
| [plotly/plotly.py](https://github.com/plotly/plotly.py) | 19,002 | 交互式结果探索，也可通过 Kaleido 导出静态图 |
| [mwaskom/seaborn](https://github.com/mwaskom/seaborn) | 14,164 | 统计分布、多组对比和置信区间可视化 |
| [rougier/scientific-visualization-book](https://github.com/rougier/scientific-visualization-book) | 11,790 | 科学可视化教材，含完整绘图示例 |
| [vega/altair](https://github.com/vega/altair) | 10,544 | 用 Python 绘制统计图、叠加图和分面图。[示例图库](https://altair-viz.github.io/gallery/) |
| [garrettj403/SciencePlots](https://github.com/garrettj403/SciencePlots) | 9,499 | Matplotlib 科研样式与版面设置 |
| [tidyverse/ggplot2](https://github.com/tidyverse/ggplot2) | 7,040 | 以图形语法编写论文统计图 |
| [PlotJuggler/PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) | 6,420 | 检查和比较机器人等实验记录的时间序列。[演示与文档](https://github.com/PlotJuggler/PlotJuggler#readme) |
| [pyvista/pyvista](https://github.com/pyvista/pyvista) | 3,941 | 网格、体数据与三维研究结果可视化 |
| [holoviz/datashader](https://github.com/holoviz/datashader) | 3,577 | 大规模点集与分布可视化 |
| [rougier/matplotlib-tutorial](https://github.com/rougier/matplotlib-tutorial) | 3,182 | Matplotlib 样式、布局和图元示例 |
| [holoviz/holoviews](https://github.com/holoviz/holoviews) | 2,927 | 用 Python 声明式组合可联动的统计与科研可视化。[示例图库](https://holoviews.org/gallery/index.html) |
| [thomasp85/patchwork](https://github.com/thomasp85/patchwork) | 2,625 | 组合 ggplot2 图表为带编号的多面板图，支持坐标轴对齐与共用图例。[布局指南](https://patchwork.data-imaginist.com/articles/guides/layout.html) |
| [jokergoo/ComplexHeatmap](https://github.com/jokergoo/ComplexHeatmap) | 1,567 | 在 R 中制作带注释的组合热图，适合模型对比、消融和其他矩阵结果。[参考手册与示例](https://jokergoo.github.io/ComplexHeatmap-reference/book/) |

## 图形生成研究与基准

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,676 | 由图像生成 SVG 代码。[CVPR 论文与示例源文件](https://github.com/joanrod/star-vector#readme) |
| [alexandre01/deepsvg](https://github.com/alexandre01/deepsvg) | 1,169 | NeurIPS 矢量图研究，用 SVG 数据生成、插值和制作图形动画。[DeepSVG 论文](https://arxiv.org/abs/2007.11301) |

<!-- catalog:end -->

## 贡献指南

欢迎通过 PR 推荐项目。请附上仓库链接、适用的论文图类型，以及可以查阅的论文、官方文档或示例。上榜项目应至少有 1,000 个 GitHub Stars。
