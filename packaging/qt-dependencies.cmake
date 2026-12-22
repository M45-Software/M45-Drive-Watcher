# Ubuntu 26.04 dropped the t64 suffix from these three Qt package names.
# Keep dpkg-shlibdeps' symbol-derived minimum versions for both alternatives.
if(CPACK_GENERATOR STREQUAL "DEB")
  foreach(package IN LISTS CPACK_PACKAGE_FILES)
    execute_process(COMMAND python3 "${CMAKE_CURRENT_LIST_DIR}/qt-dependencies.py" "${package}"
                    COMMAND_ERROR_IS_FATAL ANY)
  endforeach()
endif()
