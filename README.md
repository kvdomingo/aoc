# Advent of Code

## Prerequisites

- [mise](https://mise.jdx.dev)

```shell
mise trust -y
mise install -y
```

## Quickstart

1. Create solution template

    ```shell
    task new -- -y 2026 -d 1
    ```

2. Copy test input from today's AOC problem description to the placeholder `test.txt`.

3. Write solution in `core.py`.

4. Test solution with the test input

    ```shell
    # Use path format
    task test -- y2026/tests/test_d01.py
    ```

5. Test solution with your real input

    ```shell
    # Use module format
    task run -- y2026.d01
    ```
