# Project Config Generator Configuration

Copy this file to a project-owned path and replace placeholders.

## Discovery Scope

- `project_material_paths`: **Required**; files and directories the Skill may inspect
- `known_primary_source_paths`: Optional; explicitly authoritative sources
- `excluded_paths`: Optional; paths the Skill must not inspect

## Outputs

- `output_directory`: **Required**
- `content_config_output_path`: **Required**
- `publishing_config_output_path`: Required when publishing config is requested
- `source_inventory_output_path`: **Required**
- `workflow_status_output_path`: **Required**

All outputs must be new files unless the user explicitly authorizes modifying
an existing config.
For project-internal files, prefer project-relative paths in generated configs
and inventories. Use absolute paths only for authorized inputs outside the
project root or when the user explicitly requests them.

## Behavior

- `generate_publishing_config`: **Required**; `yes`, `no`, or `if applicable`
- `existing_config_policy`: **Required**; recommended `never modify without explicit approval`
- `preferred_path_defaults`: Optional; proposed non-live content directories
- `additional_required_fields`: Optional
- `notes`: Optional
