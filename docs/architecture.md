# AtlasSynth Reference Architecture

1. **Input Layer**: Fragments are captured manually or via lightweight scripts and stored in JSON.
2. **Collection Layer**: `Collector` instances group fragments and keep a timestamped log for each addition.
3. **Synthesis Layer**: `SynthSession` coordinates collectors and outputs a short narrative summary that can be dropped into a longer story later.
4. **CLI Layer**: `scripts/atlas_cli.py` wires up the data files to the collectors so I can manually refresh the log from the terminal.

I keep this intentionally simple because the project is a solo notebook replacement, not a production system, and every module is designed to stay readable and inspectable.
