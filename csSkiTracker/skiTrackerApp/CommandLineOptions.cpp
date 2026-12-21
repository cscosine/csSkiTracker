#include "CommandLineOptions.h"
#include <CLI/CLI.hpp>

#include <cstdlib>

CommandLineOptions::CommandLineOptions(int argc, char *argv[]) {
  CLI::App cli("Ski tracker");

  cli.add_option("filePath", this->filename, "the data file to read (.std); asked by a dialog when not given");
  cli.add_option("--s1", this->startFrame1, "start frame for camera 1 (fix)");
  cli.add_option("--s2", this->startFrame2, "start frame for camera 2");
  cli.add_option("-f,--fixedPoints", this->fixedPointsString, "fixed points: 3 int, comma separated");
  cli.add_flag("--smoke", this->smoke,
               "start, check that every OpenGL view got its context and end (exit code 0, else 1); needs filePath");

  try {
    cli.parse(argc, argv);
  } catch (CLI::ParseError const &e) {
    std::exit(cli.exit(e)); // the help, or what is wrong, printed
  }
}

CommandLineOptions::~CommandLineOptions() {}
