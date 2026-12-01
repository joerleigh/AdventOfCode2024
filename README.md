# Advent of Code 2024

AoC 2024 submissions, written in Python 3. Is it organized well? No. Is it written intelligently? Probably not. But this
is the first year I've done AoC, so I expect this to evolve and mature as I figure out the sort of problems that are
typically asked.

## Usage

Make sure to sign in to [advent of code](adventofcode.org) and copy the `session` cookie into `settings.ini`

### Set up for a given day

```shell
python3 aoc.py -y <year> -d <day> --download --template
```

This command will download and set up templates for the given day/year. `--download` downloads the day's data automatically. `--template` sets up class stubs.

Sample data (a small test dataset) is not automatically downloaded, but you can paste it into `day_x_sample.txt` manually.

### Run the day

```shell
python3 aoc.py -y <year> -d <day> -p <part> [-s]
```

Year, day, and part (1 or 2) are required. The optional `-s` flag runs the part with the provided sample data rather than the full data set.