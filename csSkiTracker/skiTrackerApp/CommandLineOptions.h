#pragma once
#include <string>

struct CommandLineOptions {
  std::string filename;
  int startFrame1 = 0;
  int startFrame2 = 0;
  std::string fixedPointsString;
  bool smoke = false;

  CommandLineOptions(int argc, char *argv[]);
  virtual ~CommandLineOptions();
};
