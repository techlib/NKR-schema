Schema documentation for the National Catalogue of Repositories (NKR), developed by the National Library of Technology, Prague within the CARDS project.

## Schema version 1.2.1

The following diagram shows the NKR domain model for version 1.2.1.

```mermaid
---
config:
  layout: elk
  elk:
    mergeEdges: false
  flowchart:
    curve: linear
    nodeSpacing: 65
    rankSpacing: 95
---
flowchart LR
    node0("AAIIntegration")
    node1("ContactList")
    node2("ControlledVocab")
    node3("ControlledVocab-Request")
    node4("FIP")
    node5("MetadataSchema")
    node6("Organization")
    node7("Project")
    node8("Repository")
    node9("RepositoryPlus")
    node10("ServiceQueue")
    node3 -->|"0..n"| node8
    node3 -->|"0..1"| node2
    node5 -->|"0..n"| node2
    node6 -->|"0..n"| node6
    node8 -->|"0..n"| node6
    node8 -->|"0..n"| node7
    node8 -->|"0..n"| node5
    node8 -->|"0..1"| node9
    node9 -->|"0..1"| node1
    node9 -->|"0..n"| node10
    node9 -->|"0..1"| node0
    node9 -->|"0..n"| node4
```
