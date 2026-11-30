#include "CommandLineOptions.h"
#include <tclap/CmdLine.h>

CommandLineOptions::CommandLineOptions(int argc, char *argv[]) {
  try {
    TCLAP::CmdLine cmd("", ' ');

    TCLAP::UnlabeledValueArg<std::string> filenameArg(
        "filePath", "filename to read. Note, a file with the same name and extension ", false, "", "string");

    TCLAP::ValueArg<int> startFrame1Arg("", "s1", "start frame for camera 1 (fix)", false, 0, "number");
    TCLAP::ValueArg<int> startFrame2Arg("", "s2", "start frame for camera 1 (fix)", false, 0, "number");
    TCLAP::ValueArg<std::string> fixedPointsStringArg("f", "fixedPoints", "Comma separated fixed points", false, "",
                                                      "3 int comma separated");
    TCLAP::SwitchArg smokeArg("", "smoke",
                              "start, check that every OpenGL view got its "
                              "context and end (exit code 0, else 1); "
                              "needs filePath",
                              false);

    cmd.add(filenameArg);
    cmd.add(startFrame1Arg);
    cmd.add(startFrame2Arg);
    cmd.add(fixedPointsStringArg);
    cmd.add(smokeArg);
    cmd.parse(argc, argv);

    this->filename = filenameArg.getValue();
    this->startFrame1 = startFrame1Arg.getValue();
    this->startFrame2 = startFrame2Arg.getValue();
    this->fixedPointsString = fixedPointsStringArg.getValue();
    this->smoke = smokeArg.getValue();

  } catch (TCLAP::ArgException &e) // catch any exceptions
  {
    std::cerr << "error: " << e.error() << " for arg " << e.argId() << std::endl;
    std::exit(-1);
  }
}

CommandLineOptions::~CommandLineOptions() {}
