# Reusable Blog Workflow 快速开始

请选择你现在要做的事情。回复阶段编号，或直接使用对应 Prompt。

## 1. 配置一个新项目

只需提供项目绝对路径：

```text
Use the project-config-generator Skill.

Project root:
/absolute/path/to/project
```

Skill 会自动生成项目配置、发布配置（如适用）、来源清单和 workflow status。

## 2. 生成博客文章

### 已有主题

```text
Use the generic-blog-content Skill.

Project config:
/absolute/path/to/project-config.md

Topic:
[主题]

Goal:
[可选：文章目标]

Reader:
[可选：目标读者]
```

### 没有主题

```text
Use the generic-blog-content Skill.

Project config:
/absolute/path/to/project-config.md

I do not have a topic yet.
```

Skill 会自动推荐方向。选择后回复：

```text
Choose direction 1 and generate the complete article.
```

## 3. 生成网站页面

```text
Use the static-blog-publisher Skill.

Publishing config:
/absolute/path/to/publishing-config.md

Final article:
/absolute/path/to/final-article.md
```

Skill 会创建本地页面、更新博客索引并提供预览方式，但不会自动 commit、push 或发布。

## 引导选择

如果还不确定需要哪种说明，回复：

```text
1. 完整指南
2. 快速开始
3. 直接开始
```

选择“直接开始”后，只需说明你要：

- 配置项目
- 生成文章
- 生成网站页面
