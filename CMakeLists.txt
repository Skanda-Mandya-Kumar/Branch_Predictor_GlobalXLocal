cmake_minimum_required(VERSION 3.16)
project(GlobalXLocal LANGUAGES CXX)
add_executable(predictor cpp/main.cpp)
target_compile_features(predictor PRIVATE cxx_std_17)
