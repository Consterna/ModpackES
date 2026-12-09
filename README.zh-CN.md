<div align="center">

<img src="src/traductor_es/ui/icono.png" alt="" width="96">

# ModpackES

**将 Minecraft 整合包翻译成西班牙语：** 任务、攻略书、KubeJS 脚本，以及所有模组的文本，只需点击几下。

*（应用程序界面和下面显示的命令均为西班牙语——原因见[常见问题](#常见问题)。）*

[![CI](https://github.com/Consterna/ModpackES/actions/workflows/ci.yml/badge.svg)](https://github.com/Consterna/ModpackES/actions/workflows/ci.yml)
[![最新版本](https://img.shields.io/github/v/release/Consterna/ModpackES?label=version)](https://github.com/Consterna/ModpackES/releases/latest)
[![GPL-3.0 许可证](https://img.shields.io/badge/license-GPL--3.0-blue)](LICENSE)
![Windows 10 和 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6)
![Minecraft 1.7.10 到 26.x](https://img.shields.io/badge/Minecraft-1.7.10%20to%2026.x-62B47A)

[Español](README.md) · [English](README.en.md) · **中文**

[**下载安装程序**](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-instalador.exe)
· [便携版](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-portable.zip)
· [使用方法](#使用方法) · [常见问题](#常见问题) · [更新日志](CHANGELOG.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/captura-claro.png">
  <img src="docs/captura.png" alt="ModpackES 窗口，显示已分析的整合包：左侧是实例卡片；右侧是步骤、模组/攻略书/任务/脚本的数量，以及「翻译 295 段文本 · US$ 0.01」按钮" width="820">
</picture>

</div>

## 功能

ModpackES 会读取你的整合包，找出所有仍是英文的内容，并用 Google 的 Gemini 或任何兼容 OpenAI 的引擎进行翻译，
包括可以在你自己电脑上免费运行的模型（LM Studio、Ollama）。它支持**任意版本**（1.7.10 到 26.x）、
**任意加载器**（Forge、NeoForge、Fabric、Quilt）和**任意启动器**，并会同时写入游戏的全部七种西班牙语变体。

- **不修改模组的 jar 文件。** 模组相关的内容会放进单独的资源包。
- **一切都有备份。** 一个按钮就能把整合包恢复到原始文本。
- **不会重复付费。** 已经翻译过的内容会保存在会被重复使用的记忆库中，甚至可以跨整合包复用（来自其他整合包的内容，只会复用那些没有疑点的部分）。
- **保留原有格式。** 颜色、链接、变量和命令都会完整保留；没有通过质量规则的内容会重试，或者宁可保留英文也不破坏游戏。

| 内容 | 格式 | 保存位置 |
|---|---|---|
| 模组文本（物品、方块、菜单、提示框） | `lang/*.json`（1.13 及以上）和 `.lang`（1.12 及更早版本），包括嵌套的 jar 文件（也包括 Fabric 和 Quilt 在 `META-INF/jars` 之外声明的 jar）、KubeJS，以及整合包自带的资源包 | `Traduccion_ES` 资源包 |
| 任务 | FTB Quests（章节内的文本、1.21+ 的 `lang/` 文件夹及其 26.x 的 JSON5 版本、1.12 的 NBT，以及奖励物品的名称，1.12 同样适用；但任务要求交出的物品名称永远不翻译，因为 FTB Quests 会比对该物品的 NBT）、BetterQuesting、HQM、Heracles | 原地翻译，并有备份 |
| 攻略书 | Patchouli（也包括某些模组自带模板显示的字段，例如 Blood Magic 的 `heading`）、Mantle（Tinkers）、Citadel（Alex's Mobs）、GuideME（AE2）、Lavender。Modonomicon 通过语言键工作 | 资源包（如果是整合包自带的书，则原地翻译） |
| KubeJS 脚本 | 玩家能看到的内容：`tell`、`notify`、`displayName`、`Text.of`、提示框、JEI/REI/EMI 的信息、REI 分组的名称、`tell` 之前由多段拼接而成的消息，以及 `runCommand` 中 `tellraw`、`title` 和 `say` 的文本 | 原地翻译，并有备份 |
| CraftTweaker 脚本 | `scripts/` 目录下 `.zs` 文件中可见的部分：`addTooltip`、`addShiftTooltip`、`displayName`、`setDisplayName`、JEI 描述（`addDescription`、`addInfo`）以及 `game.setLocalization` 的文本 | 原地翻译，并有备份 |
| 数据包与小贴士 | 函数（`.mcfunction`：`tellraw`、`title`、`say`）、成就的标题和描述、加载界面的小贴士（Tips 模组），以及战利品表给出的物品名称、描述和书面书籍。它们通过自身的路径结构被识别（`data/<命名空间>/functions/…`），无论位于 `kubejs/data`、`global_packs`、`datapacks`、`config/openloader`，还是某个存档自带的数据包中，松散文件或 `.zip` 内都可以。文本组件在 JSON（1.21.4 及以前）和 SNBT（1.21.5 起）两种格式下都有效 | 原地翻译，并有备份 |
| 主菜单（FancyMenu 和 Drippy） | 按钮文本（`label`、`hoverlabel`、`description`），以及 `config/fancymenu/customization/` 下 v3 和 v2 两种布局中 `source_mode = direct` 的文本和欢迎语。FancyMenu 自带的占位符、`%#…%` 颜色代码和 `%n%` 换行符保持不变；已经使用语言键的内容会被跳过 | 原地翻译，并有备份 |
| 光影选项 | Iris 或 Oculus 下光影包的选项菜单（`shaders/lang/en_US.lang`），优先使用游戏自身的语言。如果两个光影包用同一个键对应不同文本，则不会翻译；光影包自带的西班牙语会被直接复制 | `Traduccion_ES` 资源包（光影包本身不会被修改） |
| 模组描述 | 模组列表中每个模组的描述，使用 Mod Menu（Fabric 和 Quilt）以及 1.20.4 起 NeoForge 读取的键。Forge 没有对应的键 | `Traduccion_ES` 资源包 |
| 加载器文本 | NeoForge 或 Forge 自身的菜单、命令和通用标签名称，以及 FancyModLoader 的消息，它们的 jar 文件位于启动器的 `libraries/` 目录下。已有的西班牙语会被复制，其余部分会被翻译 | `Traduccion_ES` 资源包 |
| Origins 模组 | 起源（origin）、能力（power）和层（layer）的名称与描述（`data/<命名空间>/origins`、`powers`、`origin_layers`），存在于 jar 和数据包中，使用每个版本对应的键：Origins 1.10 及以前、以及 Forge 移植版中为纯文本本身，1.13 起为 `origin.<命名空间>.<路径>.name`。在 1.11 和 1.12 中，起源是硬编码文本，保持不变 | `Traduccion_ES` 资源包（数据文件本身不会被修改） |
| 其他菜单 | CustomMainMenu（1.12：`config/CustomMainMenu/*.json` 中的按钮、标签和欢迎语）以及 BisectHost Menu 的服务器公告（`config/bhmenu-client.toml`） | 原地翻译，并有备份 |
| 硬编码在模组代码中的文本 | 模组在其 Java 代码中直接写入的聊天消息、动作栏文本、提示框和按钮文本。资源包无法触及这些内容：应用会把它们翻译进一个表格，由 **ModpackES Runtime** 支持模组读取（仅客户端，支持 Forge 1.12.2、1.16.5、1.17.1、1.18.2、1.19.2 和 1.20.1，NeoForge 1.20.1、1.21 至 1.21.11 以及 26.1 至 26.3，以及 Fabric 1.19.4、1.20 至 1.20.6、1.21 至 1.21.11 以及 26.1 至 26.3） | 资源包内的表格；只有在你主动要求时才会安装该模组 |

模组已自带的西班牙语内容不会被改动，如果存在某个变体（例如 `es_es`），会被免费复制给其他变体。那些把文本保存在
jar 内部的旧版 Patchouli 书籍，在不修改模组的情况下无法翻译：应用会告诉你哪些是这种情况。

你选择的西班牙语变体（默认是拉丁美洲西班牙语）会写入游戏读取的所有西班牙语文件。勾选**「同时为西班牙翻译一份独立版本」**
（`--tambien-es-es`）后，`es_es` 会得到自己的翻译，使用西班牙本土的游戏用词（如「Roca」「objeto」……）。第一次会多花
一次翻译的费用；之后会直接从记忆库中取出，不再收费。这只适用于那些每种语言各有一个文件的内容（模组、书籍，以及
FTB Quests 的 `lang/` 文件夹）。直接写在章节里的脚本和任务只有一种语言，会保持你选择的那个西班牙语变体。

## 使用方法

1. 下载并安装
   [`ModpackES-instalador.exe`](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-instalador.exe)：
   它只为你的用户账户安装，不需要管理员权限，启动也更快。如果你不想安装任何东西，可以下载便携版
   [`ModpackES-portable.zip`](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-portable.zip)，
   解压整个 zip 文件后打开 `ModpackES/ModpackES.exe`。它以文件夹的形式提供，而不是一个单独的 `.exe` 文件，这是出于
   安全考虑：从「下载」文件夹直接打开的程序，可能会加载其他程序留在那里的文件。
2. 关闭 Minecraft，打开 ModpackES。
3. 在左侧栏选择实例：每张卡片会显示 Minecraft 版本、加载器，以及是否已经翻译过。来自 Prism Launcher、MultiMC、
   CurseForge、Modrinth、ATLauncher、GDLauncher 和官方启动器的实例会自动从它们各自的常规文件夹中显示出来。如果你的
   实例没有出现（例如因为你在启动器设置里移动了实例文件夹），把文件夹拖进窗口，或使用「选择文件夹…」。
4. 用右上角的标签选择引擎（见[引擎](#引擎)）。使用 Gemini 时，点击「保存密钥…」，粘贴你在
   [aistudio.google.com/apikey](https://aistudio.google.com/apikey) 获取的密钥；它会保存在 Windows 凭据管理器中，
   绝不会写入文件。使用 LM Studio 或 Ollama 则完全不需要密钥：启动它的服务器，点击「测试连接」来选择模型。
5. 点击**「分析（免费）」**。模组、书籍、任务和脚本的卡片会显示缺少多少文本，按钮上会显示预计花费。取消勾选你不想
   翻译的部分。
6. 点击**「翻译」**。完成后会激活资源包，并把游戏切换为西班牙语（可以在「高级选项」里修改）。

如果过程中断或被你取消了，重新分析再翻译一次即可：会从上次停下的地方继续。上面的步骤（引擎、分析、翻译、完成）
会提示你当前处于哪一步，Ctrl+Enter 可以按下主按钮。

顶部的齿轮图标可以切换主题（跟随 Windows、深色或浅色）以及新版本提醒。

可选的**「背景设定」**字段会告诉引擎这个整合包是关于什么的：「温馨的农场，友好的语气；『Bells』是村庄的货币」。它有助于
把握语气，以及整合包特有的术语，并按实例单独保存。

**质量**（在「高级选项」中，也对应 `--calidad`）：
- **均衡**，默认档位：带有疑点的内容会被修正一次。只有在盲测评审更偏好修正版时，修正才会被保留。大约多花 5% 的
  费用。
- **最高：** 此外，每段简短文本都会翻译三次，并通过共识选出结果，任务和书籍也会被复查。费用多 30%，加上复查的
  费用。在 Gemini 3.8 Flash 上没有带来可测量的提升：这是给犹豫不定的模型准备的选项。
- **经济：** 只做自动修正。

**自动复查**（可选，在「高级选项」中，仅适用于任务和书籍）：翻译完成后，会再向引擎发出一次请求，按照
[GEMBA-MQM](https://aclanthology.org/2023.wmt-1.64) 的方式评判每一段新翻译（准确性、术语、流畅度和风格，严重程度
分为轻微、严重或致命），被判定为致命的会指出错误并重新翻译。新译文必须通过同样的规则，并在盲测评审中（两种呈现
顺序下）都胜过旧译文，否则会保留旧译文。
你自己手动修正的内容永远不会被复查。这会提高那部分文本的费用（分析阶段已经把它计算在内），而且它给出的标记并非
绝对准确：它的作用是帮你决定哪些值得重做，而不是质量认证。

**模组代码里写死的文本**（可选）：在「高级选项」中打开「包含写在模组代码中的文本」，然后点击**「更多 ▸ 安装支持
模组」**。应用会翻译它在模组代码里找到的短语，支持模组则会把西班牙语显示在聊天框、动作栏和提示框里。它只会在文本
与表格中的内容**完全一致**时才替换（没有实时或联网翻译），能识别带有 `%s` 或 `%d` 占位符的短语并当作模板处理，
打开界面时也会替换按钮文本，在 Forge 和 NeoForge 上还会替换非物品的提示框；由界面直接绘制的文本若不借助 Mixin
则无法修改，因此不会被处理；目前支持 Forge 1.12.2、1.16.5、1.17.1、1.18.2、1.19.2 和 1.20.1，NeoForge 1.20.1、
1.21 至 1.21.11 以及 26.1 至 26.3，以及 Fabric 1.19.4、1.20 至 1.20.6、1.21 至 1.21.11 以及 26.1 至 26.3。Quilt 通过
Quilted Fabric API（最高到 1.21.1）加载 Fabric 模组，尚未在 Quilt 上测试过。Fabric 1.16.5、1.18.2 和 1.19.2 不可能
支持：这些版本的 Fabric API 没有客户端聊天事件，应用会提示这一点。**「更多 ▸ 移除支持模组」**会把它从 mods 文件夹
中移除；命令行方式：`modpackes instalar-runtime 路径 [--quitar]`，以及 `analizar`/`traducir` 的 `--java` 参数。要在
游戏里验证，请在安装了该模组、游戏为西班牙语的情况下输入 `/tellraw @s "TPA request expired!"`（或表格中的任意
一句）。

**脚本穷举模式**（可选，在「高级选项」中或使用 `--exhaustivo`）：也会翻译那些用途不明的 KubeJS 脚本短语（例如经过
整合包自带函数处理的文本）。这可能会影响脚本逻辑，因此默认关闭；所有改动都有备份，可以用「恢复原文」还原。

**「更多 ▸ 哪些内容仍是英文」**（或 `modpackes cobertura 路径 [--java]`）会列出没有被翻译的内容及原因，而不改动
任何东西：用途不明的脚本短语、出现在其他模组命令里的短语（例如 `emberstextapi queue`，应用不认识这种格式，因此
不会处理），以及写死在模组代码中、资源包无法触及的文本。分析阶段已经会提示脚本短语的情况。

**自上次翻译以来发生了什么变化：** 当整合包出了新版本时，只需再点一次「分析」。费用下方会出现类似「自上次翻译
（2026-11-12）以来：新增 40 条，修改 3 条，删除 5 条。」的提示。详细信息——按模组、按任务/书籍/脚本文件区分——
可以通过 `modpackes cambios 路径` 获取，该命令不会写入任何内容。在那里你可以看到新增的键、修改过的键、被删除的
键，以及只翻译这部分差异需要花多少钱。应用它只需点击「翻译」：已经在记忆库中的内容不会再收费。为了进行比较，
每次翻译都会在整合包的标记文件（`resourcepacks/Traduccion_ES/traductor_es.json`）中保存每段英文文本的简短哈希值，
绝不会保存文本本身。如果整合包是用更早版本的应用翻译的，没有这个索引，那么记忆库里没有的内容都会被算作新增。

**「更多 ▸ 恢复原文」**会把任务、脚本和整合包自带的书籍恢复成整合包本身的文本。翻译完成之后又发生变化的文件
（因为你更新了整合包，或是手动编辑过）不会被覆盖：它会保持原样，提示信息会指出是哪个文件。要移除模组的翻译，只需
停用资源包即可。

**「更多 ▸ 修正…」**可以在记忆库中搜索任意文本（英文或西班牙语），让你手动修改它的翻译。修正会优先于其他一切，
适用于所有出现过该文本的任务、书籍和模组，并会在你下次翻译时免费生效。如果修正后的内容缺少原文中的某个代码
（`%s`、`§a`、`$(l)`……），则不会被保存，以免破坏游戏。

> [!NOTE]
> 可执行文件暂时没有数字签名（[代码签名政策](#代码签名政策)），所以 Windows SmartScreen 第一次运行时可能会发出警告。点击「更多信息」→「仍要运行」。
> 你可以用每个版本发布页面上提供的 SHA-256 校验值，或者运行
> `gh attestation verify ModpackES-instalador.exe -R Consterna/ModpackES`（或 `ModpackES-portable.zip`），
> 以确认该文件确实是由本仓库的 GitHub Actions 构建的。

## 引擎

| 引擎 | 密钥 | 费用 | 备注 |
|---|---|---|---|
| **Gemini**（默认） | 需要，来自 Google AI Studio | 「分析」按钮估算的费用；勾选「更便宜，但更慢」可减半 | 测试最充分的引擎：Farming Crossing 4 就是用它翻译的 |
| **OpenRouter** | 需要 | 取决于你选择的模型 | 一个账号即可访问很多种模型 |
| **DeepSeek** | 需要 | 按其官方价目表计算 | 以简单的 JSON 格式返回；校验器对每段文本的处理方式相同 |
| **LM Studio** / **Ollama** | 不需要 | 免费 | 模型在你自己的电脑上运行，无需联网。质量取决于模型和硬件配置 |
| **其他兼容 OpenAI 的服务** | 可选 | 取决于该服务 | 任何提供 `/v1/chat/completions` 接口的服务器 |

所有引擎接收的指令相同，也都要经过同样的质量规则：丢失代码或恢复成英文的译文都会被舍弃。使用较小的本地模型
（参数量低于约 70 亿）时，JSON 格式出错以及留下更多英文文本的概率会更高；LM Studio 自己的文档也提到了同样的
问题。

**推荐的本地模型：Gemma 4 E2B**（Google 的 QAT Q4_0 版本，Apache 2.0 许可证）。在一次使用 400 段真实模组文本、
仅用 CPU 的测试中，它翻译了其中 397 段，chrF 得分为 73.7，使用了 3.7 GB 内存，耗时约 8 分钟。Gemma 4 E4B 的得分
高出一分（这个差距与噪音难以区分），但耗时是前者的两倍，需要将近 6 GB 内存；Qwen3.5 4B 的表现明显更差。如果你
使用 `llama-server`，请加上 `--reasoning off` 启动：否则 Gemma 会在每次回复前先「思考」，速度会慢大约 14 倍。
详情见 [docs/calidad.md](docs/calidad.md)（西班牙语）。

## 费用

使用 `gemini-3.8-flash` 时，一个大型整合包（大约 80 万个待翻译字符）的费用大约在** 2 到 2.5 美元**之间，勾选
「更便宜，但更慢」（批处理 API）可以减半，不过可能需要几分钟到几个小时不等。小型整合包只需几美分。这些是基于
Google 2026 年 11 月价格的估算：从 2027 年 1 月 1 日起，Google 会将 gemini-3.8-flash 的价格翻倍，应用已经把这一点
考虑在内。「分析」按钮会在花费任何费用之前，以一个区间的形式计算出你这个整合包的预计费用（具体数字取决于模型的
推理程度）。

Gemini 的免费额度足够用来试用，但它的每分钟和每日请求数限制，大型整合包很快就会超出。开启计费（第 1 级）后可以
一次性完成翻译。

> [!IMPORTANT]
> Gemini API 的使用条款要求用户年满 **18 周岁**。如果你未满 18 岁，请使用本地引擎（LM Studio 或 Ollama），它们
> 不会把任何内容发送到你的电脑之外。

## 多人游戏

任务和服务器端脚本是由服务器读取的。**「更多 ▸ 服务器套件…」**会生成一个 `.zip`，其中包含已翻译好的这些文件、
给玩家使用的资源包，以及使用说明。**「导出资源包…」**只会生成资源包本身，可以直接发布：包含 `pack.png`、一个
`LEEME.txt`（说明这是机器翻译、是否经过人工审核、使用了哪些引擎，以及致谢信息）、文件名中包含整合包版本号，以及
在支持该字段的版本（1.20.2 到 1.21.8）中，`pack.mcmeta` 里的 `supported_formats`。

> [!WARNING]
> 在**发布**资源包或套件之前，请检查整合包及其模组的许可证：翻译属于一种改编作品，许多许可证（保留所有权利、
> CC-BY-ND）在没有作者许可的情况下不允许发布。各平台也有自己的规则：例如 Modrinth 不允许主要由 AI 制作的项目，
> 并要求标注 AI 生成的内容。谨慎的做法是手动审核翻译并征得作者许可。如果只是自己使用，或在自己的服务器上使用，
> 则完全不需要发布任何内容。

## 分享一份翻译

一个人翻译并付费，其他人可以免费使用这份翻译。

- **「更多 ▸ 导出翻译包…」**会保存一个 `.modpackes.zip`，其中包含你记忆库中该整合包用到的部分、你对这些文本做的
  修正、你的术语表，以及整合包的信息（名称、版本、Minecraft 版本、方言、使用的模型，以及是否经过审核）。如果你
  也翻译了西班牙本土版本，它会单独包含在内。它不会携带模组或整合包本身的任何内容。
- **「更多 ▸ 导入翻译…」**会在不调用任何引擎的情况下应用一个 `.modpackes.zip`：它会保存到你的记忆库中并写入
  翻译。你自己的修正和术语表条目永远不会被覆盖。如果这个包来自整合包的其他版本，它会提示你：发生变化的部分会
  保持英文，直到你重新翻译。如果包中带有西班牙本土版本，即使你没有勾选那个选项，`es_es` 也会得到它自己的那
  一份。
- 它还可以导入一个**西班牙语资源包**（`.zip` 或文件夹），即使它在游戏中并未启用，包括其中的 Patchouli 书籍：
  它的文本会和你的模组英文内容配对，并以同样的方式进入记忆库。

整合包的名称和版本会从 BetterCompatibilityChecker（`config/bcc-common.json`、`bcc.json` 或 `bcc-common.toml`）、
Prism、CurseForge，或 `modrinth.index.json` 中读取；如果都没有，则使用文件夹的名称。

## 常见问题

<details>
<summary><b>它会不会弄坏我的整合包？</b></summary>

每一个被修改的文件，都会先在实例内的 `traductor_es/respaldo` 中备份，**「更多 ▸ 恢复原文」**可以把它们还原回去。
备份永远不会被覆盖：如果整合包更新过，旧的备份会移动到 `traductor_es/anteriores/`，每次更新对应一个文件夹；翻译
结束时，不再需要的备份会被删除，但始终会保留最近 3 次，以及 90 天以内的备份。备份记录还有一份副本
（`registro.copia.json`），以防原文件损坏。文件会以无损的方式重写（只有被翻译的文本会改变），测试会用游戏真实
使用的解析器（Gson 和 FTB Library 的 SNBT 解析器）来验证结果。
</details>

<details>
<summary><b>整合包更新之后会怎样？</b></summary>

重新分析、重新翻译即可。已经翻译过的内容会从记忆库中免费取出，只需为新增的部分付费。
</details>

<details>
<summary><b>会发送什么内容，发给谁？</b></summary>

只会发送需要翻译的文本，其中的代码已被替换为占位符，并附带模组的键作为上下文，以及你写的背景设定（如果有）。
它们只会发给你选择的引擎；使用 LM Studio 或 Ollama 时，不会有任何内容离开你的电脑。不会发送其他任何东西。应用
启动时会向 GitHub 查询是否有新版本（不会发送你的任何数据）；可以在齿轮菜单的「启动时检查新版本」中关闭。

请注意，根据 Google 的条款，Gemini 免费额度产生的数据可能会经过人工审核后用于改进其产品；开启计费后则不会。在
欧洲经济区、瑞士和英国，始终适用付费层级的条款。被发送的文本内容属于模组作者：请查阅你所使用服务商的条款。
</details>

<details>
<summary><b>为什么有些文本还是英文？</b></summary>

因为这段翻译在多次重试后仍未通过质量规则（丢失了某个代码、改变了命令的含义，或者仍然是英文）。这比强行放入
可能破坏游戏的文本要好。你可以稍后再翻译一次：只会重试还没成功的部分。
</details>

<details>
<summary><b>支持 Linux 或 macOS 吗？</b></summary>

`.exe` 文件是给 Windows 用的。代码本身是 Python，几乎所有部分都是跨平台的，但启动器检测和密钥保存功能只在
Windows 上测试过。
</details>

## 命令行

从源代码运行（见[开发](#开发)）：

```
uv run modpackes instancias
uv run modpackes analizar "实例路径"
uv run modpackes cambios "路径" [--json]   # 自上次翻译以来发生了什么变化，以及费用（仅读取，不修改）
uv run modpackes traducir "路径" [--dialecto es_es | --tambien-es-es] [--solo misiones,libros] [--lotes] [--modelo gemini-3.5-flash-lite] [--contexto "温馨的农场"] [--revisar] [--calidad economico|equilibrado|maximo]
uv run modpackes restaurar "路径"
uv run modpackes cobertura "路径" [--java]   # 哪些内容仍是英文，以及原因（仅读取，不修改）
uv run modpackes glosario listar | agregar "Death Knights" "Caballeros de la Muerte" | quitar "Fluix" | importar terminos.json
uv run modpackes exportar "路径" [文件.zip] [--revisado] [--kit]   # 可直接发布的资源包（或服务器套件）
uv run modpackes paquete exportar "路径" [文件.modpackes.zip] [--revisado] [--dialecto es_es]
uv run modpackes paquete importar "路径" 文件.modpackes.zip|资源包.zip|文件夹 [--no-activar]   # 不需要调用 API
uv run modpackes clave guardar [--motor openrouter]
uv run modpackes modelos [--motor ollama]
```

> 命令和参数本身是西班牙语——它们是应用真实的接口，并非翻译后的示例。

使用其他引擎：`--motor openrouter|deepseek|lmstudio|ollama|personalizado`，`--modelo 名称`，对于自定义引擎，还需要
`--direccion http://服务器地址/v1`。密钥也可以通过环境变量传入：`GEMINI_API_KEY` 或 `MODPACKES_CLAVE_<引擎>`
（例如 `MODPACKES_CLAVE_OPENROUTER`）。

**用户术语表**（`glosario`）是你希望始终以同样方式翻译的术语，也包括那些不应被翻译的名称
（`"Fluix": "Fluix"`）。它们优先于其他一切；如果某段译文没有使用它们，该文本会被重试并提示警告。它们保存在
应用数据文件夹下的 `glosario.json` 中，并对你翻译的所有整合包都生效。

`traducir --simular` 会在不调用任何 API 的情况下完整模拟一次翻译（只会在每段文本前加上「ES」）；请在副本上使用
它。它不会向翻译记忆库写入任何内容，这样下一次真正的翻译就不会复用那些文本。

## 它如何保护你的整合包

- 格式代码（`%s`、`§a`、`&c`、`$(l)`、`{image:…}`、`${…}`、命令、id、链接）在发送文本之前会被替换为占位符。丢失
  或凭空捏造占位符的译文会被舍弃。
- 每段译文都要通过质量规则：不能为空、不能仍是英文、长度不能异常，也不能引入新的换行符。没通过的会被重试，如果
  仍然不对，则保留英文。
- 文件会以无损的方式重写：只有被翻译的文本会改变，其余部分在字节层面完全保持一致。
- 一份包含 Minecraft 和模组官方名称的术语表，确保任务、书籍和脚本中使用相同的术语。整合包名称中反复出现的术语
  会优先翻译并固定下来，引擎在翻译每段文本时都会知道它来自哪里。
- 不依赖模型本身的检查：术语表中的专有名词会保留其大小写（如「el Anillo Cuántico」），不应翻译的名称
  （「Creeper」、某个首领的名字）会被保护起来，重复同一个词的名称（如「Mejora de Salud mejorada」）会被重试。
  重试时只会要求修正出错的那部分。
- 在一个包含 148 段参考文本的测试库中，Gemini 3.8 Flash 翻译了 100% 的内容，chrF 得分为 85，并遵守了术语表中
  的所有术语：详情和测试的局限性见 [docs/calidad.md](docs/calidad.md)（西班牙语）。

## 隐私

应用没有账户，也不发送统计数据。它只会在翻译时连接你选择的翻译引擎，以及连接 GitHub 检查新版本（可在
**Ajustes** 中关闭）。具体发送了什么、哪些留在你的电脑上：[docs/privacidad.md](docs/privacidad.md#privacy-english)（西班牙语和英语）。

## 代码签名政策

在 SignPath 批准本项目之前，发布的版本没有签名。签名之后：

Free code signing provided by [SignPath.io](https://signpath.io), certificate by
[SignPath Foundation](https://signpath.org).

- 只签名由 GitHub Actions 通过[发布工作流](.github/workflows/release.yml)从本仓库构建的安装程序和 `.exe`。
- 作者和审查者：[Cristian (Consterna)](https://github.com/Consterna)，本项目唯一的维护者。其他人的更改须通过由他审查的
  pull request 合并。
- 每次签名的批准者：[Cristian (Consterna)](https://github.com/Consterna)。
- 隐私：[docs/privacidad.md](docs/privacidad.md#privacy-english)。

## 开发

所需环境：[uv](https://docs.astral.sh/uv/)（会自行安装 Python 3.13），以及用于运行游戏解析器测试的 JDK 17 或
更高版本（Prism Launcher 自带的即可）。

```
uv sync
uv run python scripts/verificar.py            # ruff、严格模式的 pyright、compileall，以及带覆盖率的 pytest
uv run python scripts/verificar.py --rapido   # 不运行 Java 测试，也不使用真实语料库
uv run python scripts/construir_exe.py        # dist/ModpackES-portable.zip（程序所在的文件夹）
uv run python scripts/construir_exe.py --instalador  # dist/ModpackES-instalador.exe（需要 Inno Setup 6.7 及以上）
uv run python scripts/probar_exe.py           # 解压 zip、启动 .exe，并分析一个测试用整合包
uv run python scripts/probar_exe.py --instalador  # 安装到临时文件夹中进行测试，然后卸载
```

应用的数据（记忆库、术语表、偏好设置和 `registro.log`）保存在 `%LOCALAPPDATA%\traductor-es` 中；
`TRADUCTOR_ES_DATOS` 这个环境变量可以把它们移到别的文件夹。Java 测试会在 Prism Launcher 的库文件中查找 Gson，
或者使用 `TRADUCTOR_ES_GSON` 指定的 jar 文件（CI 中就是这样运行的）。在提交更改之前，请阅读
[CONTRIBUTING.md](CONTRIBUTING.md)（西班牙语）和[行为准则](CODE_OF_CONDUCT.md)。

## 致谢

部分想法来自 [MinecraftModsLocalizer](https://github.com/Y-RyuZU/MinecraftModsLocalizer)（MIT）、
[MineAI Modpack Translator](https://github.com/Thedrezik/MineAI-Modpack-Translator)（MIT）、
[mc-questing-mod-localizer](https://github.com/peunsu/mc-questing-mod-localizer)（MIT）、
[mc_translator](https://github.com/chrysoljq/mc_translator)（GPL-3.0，整合包背景设定这个想法）以及
[AutoTranslation](https://github.com/yuefdev/minecraft-ai-translator)（AGPL，仅借用想法：用户修正功能和本地
模型）。自动复查遵循 GEMBA-MQM 方法（Kocmi 和 Federmann，WMT 2023）。没有复制任何项目的代码。每个模组的格式都
参照其源代码进行了核实（FTB Quests、BetterQuesting、HQM、Heracles、Patchouli、Mantle、GuideME、Lavender）。
应用所使用的库列在 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) 中。

## 许可证

© 2026 Cristian。ModpackES 是基于 [GNU 通用公共许可证 v3.0 或更高版本](LICENSE) 的自由软件：你可以使用、研究、
修改和分享它，只要你分发的版本依然保持自由、附带源代码，并使用同一份许可证。

ModpackES 与 Mojang Studios、微软或 Google 没有任何关联。Minecraft 是 Mojang Studios 的商标。

---

*本文档是项目[西班牙语版 README](README.md) 的翻译，会尽力保持同步更新。如果两者出现不一致，以西班牙语版本为准。*
