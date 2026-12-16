// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from my_interfaces:msg/SensorData.idl
// generated code does not contain a copyright notice

#include "my_interfaces/msg/detail/sensor_data__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_my_interfaces
const rosidl_type_hash_t *
my_interfaces__msg__SensorData__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0xe9, 0xf2, 0xb8, 0x2b, 0x3d, 0x48, 0x1b, 0x05,
      0x2e, 0x55, 0x2b, 0x64, 0x87, 0x72, 0x18, 0xe8,
      0xc0, 0xf9, 0x57, 0xac, 0xf6, 0x3e, 0xc3, 0x47,
      0x39, 0xa2, 0x31, 0x25, 0x14, 0xcd, 0x47, 0xca,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char my_interfaces__msg__SensorData__TYPE_NAME[] = "my_interfaces/msg/SensorData";

// Define type names, field names, and default values
static char my_interfaces__msg__SensorData__FIELD_NAME__name[] = "name";
static char my_interfaces__msg__SensorData__FIELD_NAME__value[] = "value";

static rosidl_runtime_c__type_description__Field my_interfaces__msg__SensorData__FIELDS[] = {
  {
    {my_interfaces__msg__SensorData__FIELD_NAME__name, 4, 4},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_STRING,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {my_interfaces__msg__SensorData__FIELD_NAME__value, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_DOUBLE,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
my_interfaces__msg__SensorData__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {my_interfaces__msg__SensorData__TYPE_NAME, 28, 28},
      {my_interfaces__msg__SensorData__FIELDS, 2, 2},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "string name\n"
  "float64 value";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
my_interfaces__msg__SensorData__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {my_interfaces__msg__SensorData__TYPE_NAME, 28, 28},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 26, 26},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
my_interfaces__msg__SensorData__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *my_interfaces__msg__SensorData__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
