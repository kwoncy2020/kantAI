// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from my_interfaces:msg/SensorData.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/msg/sensor_data.h"


#ifndef MY_INTERFACES__MSG__DETAIL__SENSOR_DATA__STRUCT_H_
#define MY_INTERFACES__MSG__DETAIL__SENSOR_DATA__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'name'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/SensorData in the package my_interfaces.
typedef struct my_interfaces__msg__SensorData
{
  rosidl_runtime_c__String name;
  double value;
} my_interfaces__msg__SensorData;

// Struct for a sequence of my_interfaces__msg__SensorData.
typedef struct my_interfaces__msg__SensorData__Sequence
{
  my_interfaces__msg__SensorData * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} my_interfaces__msg__SensorData__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MY_INTERFACES__MSG__DETAIL__SENSOR_DATA__STRUCT_H_
