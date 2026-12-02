# Awesome AI Figure Skills

面向 AI 论文作者的绘图资源索引。按图的用途选工具、找参考、检查可编辑源文件。当前收录 **91 个 GitHub 仓库**。

[![Daily Stars refresh](https://github.com/pork-pay/awesome-ai-figure-skills/actions/workflows/stars.yml/badge.svg)](https://github.com/pork-pay/awesome-ai-figure-skills/actions/workflows/stars.yml)

<!-- stars:start -->
## 🏆 分类 Stars 榜首

GitHub Stars · 2026-12-02（北京时间） · 数据覆盖 **91/91**。

| 分类 | 当前榜首 | Stars | 数据覆盖 |
| --- | --- | ---: | ---: |
| 论文绘图 Skill 与自动配图 | [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | 7,721 | 23/23 |
| AI 网络架构图 | [huggingface/diffusers](https://github.com/huggingface/diffusers) | 34,998 | 16/16 |
| Agent 论文图与系统流程 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94,744 | 13/13 |
| 后训练方法图与训练系统 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | 98,030 | 14/14 |
| 可编辑流程图与矢量制图 | [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 136,751 | 13/13 |
| 结果图与论文风格复现 | [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) | 55,212 | 11/11 |
| 图形生成研究与基准 | [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,659 | 1/1 |

<!-- stars:end -->

## 按需求找工具

| 要画什么 | 从这里开始 |
| --- | --- |
| Transformer、DiT、CNN 架构图 | [OpenTikZ](https://github.com/opentikz/opentikz) 找模板，[Torchview](https://github.com/mert-kurttutan/torchview) 核对前向节点和张量形状 |
| Agent、RAG、多智能体方法图 | [AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery) 找构图，[LangGraph](https://github.com/langchain-ai/langgraph) 核对状态、分支和循环 |
| SFT、DPO、PPO、GRPO 后训练流程 | [TRL](https://github.com/huggingface/trl) 查训练算法，[veRL](https://github.com/verl-project/verl) 查 rollout、训练和权重同步 |
| 可编辑论文主图 | [Codex Paper Figure](https://github.com/pengqianhan/codex-paper-figure-skill) 走 draw.io，[paper-to-figures](https://github.com/lancorrect/paper-to-figures) 走 PowerPoint，[OpenTikZ](https://github.com/opentikz/opentikz) 走 LaTeX |
| 结果图、消融和学习曲线 | [paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) 找复现示例，[Matplotlib](https://github.com/matplotlib/matplotlib) 维护绘图代码 |

榜单按已收录仓库的 GitHub Stars 排序，每天北京时间 09:23 由 GitHub Actions 计划刷新。空值用「—」表示。条目来自项目公开文档或仓库资料。安装兼容性、API 费用与可编辑性以各项目文档为准。

## 论文绘图 Skill 与自动配图

涵盖可安装 Skill、科研图生成系统和相关索引。条目说明标出已查到的工作流或源文件格式。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | 7,721 | 原论文项目入口与作者更新，官方实现见 PaperVizAgent |
| [Haojae/scipilot-figure-skill](https://github.com/Haojae/scipilot-figure-skill) | 2,949 | Claude Code 科研配图 Skill |
| [OpenDCAI/Paper2Any](https://github.com/OpenDCAI/Paper2Any) | 2,833 | 从论文生成可编辑科研配图与技术路线图 |
| [llmsresearch/paperbanana](https://github.com/llmsresearch/paperbanana) | 2,514 | PaperBanana 社区实现，提供 CLI、MCP 和 Claude Code Skills |
| [ResearAI/AutoFigure](https://github.com/ResearAI/AutoFigure) | 1,968 | 从科学文本生成研究插图 |
| [yejy53/Editable-Design](https://github.com/yejy53/Editable-Design) | 1,286 | 参考图驱动的可编辑设计工作流 |
| [Trae1ounG/paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills) | 1,005 | 顶会论文图表复现与科研绘图 Skill |
| [google-research/papervizagent](https://github.com/google-research/papervizagent) | 609 | PaperBanana 官方实现，基于参考图生成方法图和统计图 |
| [kael-odin/awesome-academic-research-skills](https://github.com/kael-odin/awesome-academic-research-skills) | 300 | 中文科研 Skill 索引，包含绘图工具 |
| [opentikz/opentikz](https://github.com/opentikz/opentikz) | 251 | TikZ 模板和图标库，附 Claude Code Skill，支持 Codex 按说明调用 |
| [qhy991/Scientific-Figure-Design](https://github.com/qhy991/Scientific-Figure-Design) | 51 | 生成逐对象可编辑的 draw.io 源文件和发布用导出 |
| [plbbl/academic-diagram-skill](https://github.com/plbbl/academic-diagram-skill) | 35 | 学术架构图 Skill，附有出处的配图参考 |
| [pengqianhan/codex-paper-figure-skill](https://github.com/pengqianhan/codex-paper-figure-skill) | 34 | 面向 Codex 的论文配图工作流，生成 draw.io 图稿 |
| [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills) | 27 | 综合科研 Skill 索引，含配图和统计图章节 |
| [efradeca/freepaperbanana](https://github.com/efradeca/freepaperbanana) | 24 | PaperBanana 社区复现，支持迭代润色 |
| [Krisocer/FigureWeave](https://github.com/Krisocer/FigureWeave) | 22 | 从方法文本重建 SVG 图稿 |
| [fengmo11/awesome-paper-research-skills](https://github.com/fengmo11/awesome-paper-research-skills) | 15 | 按研究环节收录 Skill 和仓库 |
| [JeonSeongHu/paper-to-figma](https://github.com/JeonSeongHu/paper-to-figma) | 7 | 从论文草稿生成可编辑 Figma 图稿 |
| [guangzhaoli/image2editable](https://github.com/guangzhaoli/image2editable) | 4 | 图像或论文到可编辑 SVG/PPTX 的工作流 |
| [javidmardanov/paper-banana-skill](https://github.com/javidmardanov/paper-banana-skill) | 3 | 以方法描述生成插图，也支持基于代码的统计图 |
| [lancorrect/paper-to-figures](https://github.com/lancorrect/paper-to-figures) | 3 | Codex 和 Claude Code 可用，输出原生 PPTX 图形 |
| [Mishrakshitij/paper-figure-creation-skill](https://github.com/Mishrakshitij/paper-figure-creation-skill) | 3 | 论文架构图与结果图的绘制 Skill |
| [lifugithub/autofigure-edit](https://github.com/lifugithub/autofigure-edit) | 0 | 方法文本到可编辑 SVG，附浏览器编辑器 |

## AI 网络架构图

模型结构工具可用来核对算子、连线和维度，模型仓库可用于追溯方法实现。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | 34,998 | 扩散模型实现参考，适合核对去噪、调度器与条件注入 |
| [openai/CLIP](https://github.com/openai/CLIP) | 34,690 | 双塔图文编码与对比学习示意的源项目 |
| [lutzroeder/netron](https://github.com/lutzroeder/netron) | 33,754 | 从真实模型文件检查节点、连接和张量形状 |
| [HarisIqbal88/PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) | 25,125 | 用 LaTeX/TikZ 源文件绘制 CNN 等网络结构 |
| [dair-ai/ML-Visuals](https://github.com/dair-ai/ML-Visuals) | 17,467 | 机器学习论文和演示可复用的可视化素材 |
| [facebookresearch/dinov2](https://github.com/facebookresearch/dinov2) | 13,586 | 自监督视觉模型和特征可视化参考 |
| [jacobgil/pytorch-grad-cam](https://github.com/jacobgil/pytorch-grad-cam) | 13,023 | 生成模型归因与注意区域示意，可作为定性图素材 |
| [poloclub/transformer-explainer](https://github.com/poloclub/transformer-explainer) | 9,248 | 交互式 Transformer 机制参考，可核对注意力和 token 流 |
| [facebookresearch/DiT](https://github.com/facebookresearch/DiT) | 8,665 | DiT 结构参考，可核对 adaLN-Zero 和残差分支 |
| [alexlenail/NN-SVG](https://github.com/alexlenail/NN-SVG) | 5,704 | 在浏览器中制作并导出网络架构 SVG |
| [bbycroft/llm-viz](https://github.com/bbycroft/llm-viz) | 5,606 | 交互式 GPT 结构与张量计算可视化 |
| [szagoruyko/pytorchviz](https://github.com/szagoruyko/pytorchviz) | 3,503 | 可视化 PyTorch 自动求导计算图 |
| [gwding/draw_convnet](https://github.com/gwding/draw_convnet) | 2,868 | 以脚本生成卷积网络结构图 |
| [mert-kurttutan/torchview](https://github.com/mert-kurttutan/torchview) | 1,094 | 将 PyTorch 前向计算转为带形状的结构图 |
| [paulgavrikov/visualkeras](https://github.com/paulgavrikov/visualkeras) | 663 | 用 Python 绘制 Keras 网络层和分支 |
| [HaozheZhang6/archscope](https://github.com/HaozheZhang6/archscope) | 4 | 从模型代码生成分层架构和训练流程示意图 |

## Agent 论文图与系统流程

图库用于找构图，Agent 框架用于核对角色、工具调用、状态与反馈回路。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94,744 | 软件 Agent 与执行环境交互的系统参考 |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,553 | 软件开发角色分工与工作流参考 |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,966 | 多 Agent 协作和消息路由参考 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,431 | 多 Agent 角色、任务和编排参考 |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53,106 | RAG 数据索引、检索和生成流程参考 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 45,705 | 有状态 Agent 图、分支和循环工作流参考 |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | 39,344 | 语言模型模块与优化管线参考 |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 30,982 | Agent 交接、工具调用与运行轨迹参考 |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | 20,910 | 代码 Agent 与工具环境循环参考 |
| [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) | 19,323 | 检索、重排与语义匹配流程参考 |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,088 | 多 Agent 角色协作与通信参考 |
| [qwdwqfwq/topconf-paper-figure-gallery](https://github.com/qwdwqfwq/topconf-paper-figure-gallery) | 2,583 | 顶会 Figure 1 与 teaser 参考图库 |
| [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery) | 189 | Agent 论文图参考图库 |

## 后训练方法图与训练系统

以下为方法与系统参考。画图时可据此标注数据流、训练时序、策略与奖励模型、rollout 和权重同步。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 98,030 | 推理调度和 KV cache 机制参考 |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 80,632 | 高效微调和强化学习训练流程参考 |
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76,355 | SFT、偏好优化与模型微调流程参考 |
| [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | 43,384 | 分布式训练与 ZeRO 切分示意参考 |
| [verl-project/verl](https://github.com/verl-project/verl) | 24,435 | RL 后训练的采样与更新拓扑参考 |
| [huggingface/peft](https://github.com/huggingface/peft) | 21,940 | LoRA 等参数高效微调模块参考 |
| [huggingface/trl](https://github.com/huggingface/trl) | 19,888 | SFT、DPO、PPO、GRPO 等训练方法参考 |
| [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | 18,609 | 数据、张量与流水线并行拓扑参考 |
| [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) | 12,763 | 微调配置、数据配方和训练流程参考 |
| [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | 10,195 | 分布式 RLHF、推理采样和训练组件参考 |
| [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) | 4,867 | 视频生成训练与推理方法参考 |
| [allenai/open-instruct](https://github.com/allenai/open-instruct) | 3,955 | 开源语言模型指令微调和后训练流程参考 |
| [NVIDIA-NeMo/RL](https://github.com/NVIDIA-NeMo/RL) | 2,175 | 分布式 LLM 后训练与 RLHF 算法实现参考 |
| [jannerm/ddpo](https://github.com/jannerm/ddpo) | 580 | 扩散模型奖励优化与采样轨迹参考 |

## 可编辑流程图与矢量制图

保存原生图稿或制图代码，方便复审时移动模块、改连线和调整字号。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 136,751 | 支持逐对象编辑和 .excalidraw 源文件 |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | 91,326 | 文本定义流程、时序和状态图，可导出 SVG |
| [typst/typst](https://github.com/typst/typst) | 57,630 | 论文排版和可编程矢量图形基础 |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | 51,701 | 可编程画布和独立图元编辑 |
| [manimcommunity/manim](https://github.com/manimcommunity/manim) | 43,225 | 用代码生成机制演示、动画与静态帧 |
| [mingrammer/diagrams](https://github.com/mingrammer/diagrams) | 42,840 | Python 定义系统架构图，适合组件和服务拓扑 |
| [d2lang/d2](https://github.com/d2lang/d2) | 26,011 | 文本定义系统图并导出 SVG |
| [plantuml/plantuml](https://github.com/plantuml/plantuml) | 13,460 | 用文本绘制组件、活动和时序图 |
| [vega/vega](https://github.com/vega/vega) | 12,061 | 以 JSON 维护数据驱动图形，可渲染为 SVG |
| [jgraph/drawio](https://github.com/jgraph/drawio) | 9,702 | 图形化编辑模块、箭头，保存为 .drawio |
| [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS) | 6,437 | 以代码生成原生 PowerPoint 形状和文字 |
| [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp) | 5,935 | 将流程图生成和编辑接入 MCP |
| [pgf-tikz/pgf](https://github.com/pgf-tikz/pgf) | 1,380 | 直接维护 TikZ 源文件，在 LaTeX 中编译矢量图 |

## 结果图与论文风格复现

覆盖消融、误差、学习曲线、定性对比和常用统计绘图工具。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) | 55,212 | 分割掩膜和定性对比面板参考 |
| [huggingface/lerobot](https://github.com/huggingface/lerobot) | 29,206 | 机器人轨迹和策略训练的可视化参考 |
| [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 23,585 | 消融、学习曲线和多面板统计图，可导出 PDF/SVG |
| [plotly/plotly.py](https://github.com/plotly/plotly.py) | 18,960 | 交互式结果探索，也可通过 Kaleido 导出静态图 |
| [mwaskom/seaborn](https://github.com/mwaskom/seaborn) | 14,131 | 统计分布、多组对比和置信区间可视化 |
| [rougier/scientific-visualization-book](https://github.com/rougier/scientific-visualization-book) | 11,744 | 科学可视化教材，含完整绘图示例 |
| [garrettj403/SciencePlots](https://github.com/garrettj403/SciencePlots) | 9,452 | Matplotlib 科研样式与版面设置 |
| [tidyverse/ggplot2](https://github.com/tidyverse/ggplot2) | 7,031 | 以图形语法编写论文统计图 |
| [pyvista/pyvista](https://github.com/pyvista/pyvista) | 3,890 | 网格、体数据与三维研究结果可视化 |
| [holoviz/datashader](https://github.com/holoviz/datashader) | 3,574 | 大规模点集与分布可视化 |
| [rougier/matplotlib-tutorial](https://github.com/rougier/matplotlib-tutorial) | 3,181 | Matplotlib 样式、布局和图元示例 |

## 图形生成研究与基准

用于追踪图形生成、图表理解和矢量化研究。

| 仓库 | Stars | 用途 |
| --- | ---: | --- |
| [joanrod/star-vector](https://github.com/joanrod/star-vector) | 4,659 | 由图像生成 SVG 代码 |

## 提交资源

欢迎通过 PR 提交仓库链接、适用图型和一句用途说明。绘图 Skill 可补充支持的 Agent、API 依赖和原生源文件格式。已有实测结果的条目请附输入、原始输出、源文件、版本与日期，并说明是否在目标编辑器里验证过可编辑性。
