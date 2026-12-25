# physics-lab-report

一个面向 DeepSeek Harness（DSH）的物理实验报告 skill。它把“原始数据照片 → 数据转录 → 计算与复核 → 网页填写 → 提交前确认”组织成可重复的流程。

> **限定网站：本 skill 只适用于 [`http://aryun.ustcori.com:9092/ReportStudent/SStartPage/SShouYe`](http://aryun.ustcori.com:9092/ReportStudent/SStartPage/SShouYe) 对应的“科大奥锐物理虚拟仿真实验中心”。** 其他实验网站、其他学校或厂商的平台、其他部署地址均不适用于当前版本；即使界面相似，也不能直接套用，需另行核实和适配。

> 这个 skill 不会替你编造实验数据、实验现象、手写过程或签名，也不会跳过最终提交确认。

## 限定网站界面预览

**登录页**

![科大奥锐物理虚拟仿真实验中心登录页](docs/screenshots/01-login.png)

**登录后的“仿真实验”列表页**

![仿真实验列表页](docs/screenshots/02-simulation-list.png)

以上截图仅用于展示本 skill 已适配的限定站点；实际页面可能更新，使用时以当前页面为准。

## 它能做什么

- 根据原始照片逐项转录实验数据，区分测量值、给定常数和计算值。
- 在“仿真实验”中定位对应实验和已有报告草稿。
- 用独立计算和校验步骤处理曲率半径、不确定度等计算。
- 在保留网页原有格式的前提下填写富文本、数据表和原始数据照片。
- 在缺数据、缺签名材料、要提交或出现异常时停下来询问。
- 把新核实的实验模板和页面操作写回实验卡，供后续使用。

## 安全与学术诚信

- 只使用用户提供的真实实验数据和签名材料。
- 不生成或伪造手写光路图、演算过程和签章照片。
- 不保存账号、密码、验证码、Cookie，也不把学生个人信息写入 skill。
- 默认停在最终提交前；必须由用户查看摘要并明确确认后才提交。
- 站点和指导书的规则优先于 skill 中的任何记录。

## 安装

### 方式一：下载 ZIP

1. 下载本仓库的 ZIP 并解压。
2. 把文件夹命名为 `physics-lab-report`（或解压后的目录本来就是这个名称）。
3. 放到 DSH 的用户级 skill 目录：
   - Windows：`C:\Users\<你的用户名>\.dsh\skills\physics-lab-report\`
   - macOS / Linux：`~/.dsh/skills/physics-lab-report/`
4. 确认存在 `.../.dsh/skills/physics-lab-report/SKILL.md`。
5. 新开一个 DSH 会话；若尚未加载，重启 DSH。

Windows PowerShell 示例（把 ZIP 路径换成实际路径）：

```powershell
New-Item -ItemType Directory -Force "$HOME\.dsh\skills" | Out-Null
Expand-Archive .\dsh-physics-lab-report-main.zip -DestinationPath "$HOME\.dsh\skills" -Force
```

如果解压后的目录带了 `-main` 后缀，请将目录重命名为 `physics-lab-report`。

### 方式二：复制到项目

只想在某个项目中启用时，可以把本文件夹放到项目根目录的 `.dsh/skills/physics-lab-report/`。

## 使用

安装后无需特殊命令，直接对 DSH 说：

```text
用 physics-lab-report 填写【实验名称】的实验报告，下面是数据表照片和报告要求。
```

每次建议提供：

1. 完整、清晰的数据表照片（包含表头、单位、行列和测量条件）；
2. 实验指导或老师对计算、有效数字和报告格式的要求（若与网站不同）；
3. 报告要求的手绘光路图、演算过程、签章原始记录等真实照片。

遇到缺项时，助手会先列出问题；填完后会先给出数据、计算、填写项和待补材料，再等待你的提交确认。

## 当前覆盖范围

- 限定站点：`http://aryun.ustcori.com:9092` 的“科大奥锐物理虚拟仿真实验中心”（`/ReportStudent/`），入口为 `/ReportStudent/SStartPage/SShouYe`。其他实验网站不适用。
- 已实查实验卡：**干涉法测微小量（牛顿环）**，包含报告栏目、数据表结构、曲率半径公式和不确定度计算方式。
- 站点 UI 和实验模板可能更新；每次使用时应以当前页面为准。没有实验卡的新实验会先读取当前页面和指导书，再处理。

### 关于不确定度

站点或指导书没有给出完整的数值不确定度评定细则时，skill 会把所选方法写清并交给用户确认，不会把一种习惯做法当成唯一规定。换一组数据或换老师要求时应重新核对。

## 项目结构

```text
physics-lab-report/
├── SKILL.md
├── references/
│   ├── site-map.md
│   └── experiments/
│       └── interference-small-quantity.md
├── templates/
│   ├── data-intake.md
│   ├── field-map.md
│   └── pre-submit-checklist.md
└── scripts/
    └── lab_calc.py
```

- `SKILL.md`：DSH 会加载的主流程和边界。
- `references/`：站点操作记录、实验卡。
- `templates/`：数据转录、字段对应和提交前检查模板。
- `scripts/lab_calc.py`：均值、标准差、A 类不确定度、相对不确定度合成、线性拟合等通用辅助；不会代替课程规定。

此仓库本身就是一个 DSH 用户级 skill 目录，根目录的 `SKILL.md` 是入口。

`docs/screenshots/` 存放限定站点的界面预览截图，仅用于 README 展示。

## 参与贡献

- 欢迎补充**已经实查**的新实验卡、测试或更清楚的安装文档。
- PR 中不要包含学生姓名、学号、原始实验照片、签名、账号或任何密钥。
- 新增计算规则时请说明依据（实验指导、老师要求或可核查的公开来源），并把“站点规定”和“默认假设”分开。
- 提交前请检查 Markdown、脚本自检和改动范围。

```bash
python scripts/lab_calc.py --selftest
```

## 许可

本项目采用 [MIT License](LICENSE)。

本项目为个人独立制作，与科大奥锐、任何高校或 DeepSeek 官方均无隶属、合作或背书关系。请遵守所在学校的学术规范以及实验网站的使用条款。
