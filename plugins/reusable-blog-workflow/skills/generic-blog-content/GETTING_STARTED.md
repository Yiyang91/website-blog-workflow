# Reusable Blog Workflow 使用指南

这个工作流可以把项目资料和一个模糊想法，逐步转化为经过研究、声明检查、编辑审校并可交付发布的完整博客文章。

整个流程分为三个阶段：

1. **项目配置**：识别项目、目标读者、品牌语气、可信来源、声明边界和网站结构。
2. **文章生成**：确定选题与方向，完成研究，并生成 Brief、Draft 和 Final Article。
3. **网站发布**：将确认后的 Final Article 转换为博客页面、更新博客索引并提供本地预览方式。

你不需要指定每个阶段应创建哪些文件，也不需要重复说明研究、审核或命名规则。Skill 会按照工作流自动完成这些步骤，仅在确实需要人工判断时暂停并提出明确问题。

工作流不会自动 commit、push、deploy 或公开发布网站。

## 第一阶段：配置项目

第一次在一个项目中使用时，只需提供项目的绝对路径：

```text
Use the project-config-generator Skill.

Project root:
/absolute/path/to/project
```

Skill 会自动检查项目资料和网站结构，建立内容与发布配置、来源清单和工作流状态。

完成后，它会说明：

- 当前哪些内容已经可以继续
- 哪些信息仍然缺失或存在冲突
- 哪些部分需要人工审核
- 下一步应该回复什么

这个阶段不会撰写文章，也不会修改网站文件。

## 第二阶段：生成文章

### 已经有主题

提供项目配置路径和基本写作目标：

```text
Use the generic-blog-content Skill.

Project config:
/absolute/path/to/project-config.md

Topic:
[文章主题]

Goal:
[文章希望达到的目的]

Reader:
[文章写给谁]
```

Skill 会自动：

- 整理用户输入
- 判断文章方向和类型
- 确定合理篇幅
- 判断是否需要 FAQ
- 搜索并核验必要资料
- 生成 Brief、Draft 和 Final Article
- 仅在高风险或需要声明追踪时生成 Audit

`Goal` 或 `Reader` 不清楚时可以省略。Skill 会尝试从项目资料中提出合理方向；只有不同选择会显著影响受众、产品定位或声明时，才会暂停询问。

### 不知道写什么

只需发送：

```text
Use the generic-blog-content Skill.

Project config:
/absolute/path/to/project-config.md

I do not have a topic yet.
```

Skill 会根据项目资料、目标读者、产品定位、来源边界和现有内容，自动生成不同的选题建议并推荐最合适的方向。

选择后回复：

```text
Choose direction 2 and generate the complete article.
```

### 可选要求

只有确实需要时再添加：

```text
Must mention:
[必须包含的内容]

Must avoid:
[禁止内容]

References:
[参考链接或资料]

Preferred length:
[可选篇幅]
```

这个阶段只创建本地内容文件，不会修改或发布网站。

## 第三阶段：生成网站页面

确认 Final Article 后，提供发布配置和文章路径：

```text
Use the static-blog-publisher Skill.

Publishing config:
/absolute/path/to/publishing-config.md

Final article:
/absolute/path/to/final-article.md
```

Skill 会自动：

- 检查文章是否适合公开发布
- 创建本地博客页面
- 更新博客索引
- 添加必要的 SEO metadata
- 按已确认的配置处理导航
- 检查页面和链接
- 提供本地预览命令和地址

它只修改本地网站文件，不会自动 commit、push、deploy 或公开发布。

## 最简使用流程

### 1. 配置项目

```text
Use the project-config-generator Skill.
Project root: /absolute/path/to/project
```

### 2. 获取选题

```text
Use the generic-blog-content Skill.
Project config: /absolute/path/to/project-config.md
I do not have a topic yet.
```

### 3. 生成文章

```text
Choose direction 1 and generate the complete article.
```

### 4. 生成网站页面

```text
Use the static-blog-publisher Skill.
Publishing config: /absolute/path/to/publishing-config.md
Final article: /absolute/path/to/final-article.md
```

Skill 会自动处理文件结构、命名、研究、引用、声明审核、文章长度和 FAQ 判断。你只需要提供项目位置、表达写作目标，并确认真正需要人工判断的事项。
