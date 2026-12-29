project(skiTrackerApp LANGUAGES CXX)

cs_add_executable(skiTrackerApp)
cs_add_executable(csSkiTracker::skiTrackerApp ALIAS skiTrackerApp)

cs_find_package(skiTrackerApp PUBLIC Eigen3 REQUIRED CONFIG)
cs_find_package(skiTrackerApp PUBLIC Qt6 COMPONENTS Core Widgets REQUIRED CONFIG)
cs_find_package(skiTrackerApp PUBLIC csVisOpenGL REQUIRED COMPONENTS csVisOpenGL renderers painters CONFIG)
cs_find_package(skiTrackerApp PUBLIC CLI11 REQUIRED CONFIG)
cs_find_package(skiTrackerApp PUBLIC csNelson REQUIRED COMPONENTS csNelson CONFIG)
cs_find_package(skiTrackerApp PUBLIC csCamera REQUIRED COMPONENTS csCamera CONFIG)
cs_find_package(skiTrackerApp PUBLIC csLie REQUIRED COMPONENTS csLie CONFIG)

cs_target_sources(
  skiTrackerApp
  PRIVATE
    Camera3dPointReprojectionError.cpp
    Camera3dPointReprojectionError.h
    CameraCalibSection.cpp
    CameraCalibSection.h
    CameraNode.cpp
    CameraNode.h
    CameraNode.hpp
    CameraPosePointNodeBase.cpp
    CameraPosePointNodeBase.h
    CommandLineOptions.cpp
    CommandLineOptions.h
    main.cpp
    PointNode.cpp
    PointNode.h
    PoseNode.cpp
    PoseNode.h
    ProblemDescription.cpp
    ProblemDescription.h
    ProjectionMatrixEstimate.cpp
    ProjectionMatrixEstimate.h
    SkierModel.cpp
    SkierModel.h
    Triangulate.cpp
    Triangulate.h
    Visualizer.cpp
    Visualizer.h
    Window.cpp
    Window.h
    WindowPlots.cpp
    Window.ui
)

set_target_properties(skiTrackerApp PROPERTIES AUTOMOC ON)
set_target_properties(skiTrackerApp PROPERTIES AUTOUIC ON)
set_target_properties(skiTrackerApp PROPERTIES AUTORCC ON)

cs_target_link_libraries(
  skiTrackerApp
  PUBLIC
    csSkiTracker::dataReader
    Eigen3::Eigen
    Qt6::Core
    Qt6::Widgets
    csVisOpenGL::csVisOpenGL
    csVisOpenGL::painters
    csVisOpenGL::renderers
    csCamera::csCamera
    csLie::csLie
    csNelson::csNelson
    CLI11::CLI11
)

cs_install_target(skiTrackerApp COMPONENT skiTrackerApp DEFAULT)

# deployment: a folder that runs on another machine, made by the install (Release), with the Qt plugins of a GUI
# application (csCMake cs_deployment_qt_gui, offscreen too) and the sample dataset (data/), on which the smoke run
# starts the application
cs_deployment(app TARGETS skiTrackerApp)
cs_deployment(app FILES "${CMAKE_CURRENT_LIST_DIR}/../../datasets/sample_data.std" DESTINATION data)
cs_deployment_qt_gui(app OFFSCREEN)

# licenses/ of the deployment: the license of csSkiTracker, the notices and license texts of what it contains
# (licenses/THIRD-PARTY-NOTICES.md)
set(licenses_dir "${CMAKE_CURRENT_LIST_DIR}/../../licenses")
cs_deployment(
  app
  FILES
    "${CMAKE_CURRENT_LIST_DIR}/../../LICENSE"
    "${licenses_dir}/THIRD-PARTY-NOTICES.md"
    "${licenses_dir}/Qt-third-party-notices.md"
    "${licenses_dir}/CLI11-LICENSE.txt"
    "${licenses_dir}/cscosine-LICENSE.txt"
    "${licenses_dir}/libassert-LICENSE.txt"
    "${licenses_dir}/cpptrace-LICENSE.txt"
    "${licenses_dir}/libdwarf-COPYING.txt"
    "${licenses_dir}/libdwarf-LIBDWARFCOPYRIGHT.txt"
    "${licenses_dir}/zstd-LICENSE.txt"
  DIRECTORY "${licenses_dir}/texts"
  DESTINATION licenses
)
