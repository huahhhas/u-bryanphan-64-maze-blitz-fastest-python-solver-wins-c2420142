# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/huahhhas/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/huahhhas/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest-path solver for the [make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty **64-Maze Blitz: Fastest Python Solver Wins**.

## Approach

Plain BFS from `S`, on a flat grid padded with walls so the hot loop needs no
bounds checks. Integer cell indices only (no tuples, dicts, or sets), a flat
distance list, and a `collections.deque` of ints. Input is read whole and
split once; output is one line per maze with the fewest steps, or `-1` when
the exit is unreachable.

## Usage

Reads the batch from `/input/<id>.in` (the only file in `/input`) and writes
answers to `/output/<id>.out`. With no `/input/*.in` file present it falls
back to reading stdin and printing answers to stdout:

```sh
python3 main.py < batch.in
```

Python 3.13, standard library only, deterministic, no network.

## License

MIT — see [LICENSE](LICENSE).
