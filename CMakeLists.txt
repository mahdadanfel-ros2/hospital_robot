cmake_minimum_required(VERSION 3.8)
project(hospital_robot)

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclpy REQUIRED)

# Installer les scripts Python
ament_python_install_package(${PROJECT_NAME})

install(PROGRAMS
  hospital_robot/walk_controller.py
  DESTINATION lib/${PROJECT_NAME}
)

# Installer les dossiers urdf, launch, worlds
install(DIRECTORY
  urdf
  DESTINATION share/${PROJECT_NAME}
)

if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/launch")
  install(DIRECTORY launch
    DESTINATION share/${PROJECT_NAME}
  )
endif()

if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/worlds")
  install(DIRECTORY worlds
    DESTINATION share/${PROJECT_NAME}
  )
endif()

ament_package()
