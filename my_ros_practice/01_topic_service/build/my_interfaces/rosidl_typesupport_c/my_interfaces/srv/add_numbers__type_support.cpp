// generated from rosidl_typesupport_c/resource/idl__type_support.cpp.em
// with input from my_interfaces:srv/AddNumbers.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "my_interfaces/srv/detail/add_numbers__struct.h"
#include "my_interfaces/srv/detail/add_numbers__type_support.h"
#include "my_interfaces/srv/detail/add_numbers__functions.h"
#include "rosidl_typesupport_c/identifier.h"
#include "rosidl_typesupport_c/message_type_support_dispatch.h"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_c/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace my_interfaces
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _AddNumbers_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _AddNumbers_Request_type_support_ids_t;

static const _AddNumbers_Request_type_support_ids_t _AddNumbers_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _AddNumbers_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _AddNumbers_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _AddNumbers_Request_type_support_symbol_names_t _AddNumbers_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, my_interfaces, srv, AddNumbers_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, my_interfaces, srv, AddNumbers_Request)),
  }
};

typedef struct _AddNumbers_Request_type_support_data_t
{
  void * data[2];
} _AddNumbers_Request_type_support_data_t;

static _AddNumbers_Request_type_support_data_t _AddNumbers_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _AddNumbers_Request_message_typesupport_map = {
  2,
  "my_interfaces",
  &_AddNumbers_Request_message_typesupport_ids.typesupport_identifier[0],
  &_AddNumbers_Request_message_typesupport_symbol_names.symbol_name[0],
  &_AddNumbers_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t AddNumbers_Request_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_AddNumbers_Request_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
  &my_interfaces__srv__AddNumbers_Request__get_type_hash,
  &my_interfaces__srv__AddNumbers_Request__get_type_description,
  &my_interfaces__srv__AddNumbers_Request__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace my_interfaces

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, my_interfaces, srv, AddNumbers_Request)() {
  return &::my_interfaces::srv::rosidl_typesupport_c::AddNumbers_Request_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__struct.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__type_support.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__functions.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
// already included above
// #include "rosidl_typesupport_c/message_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_c/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace my_interfaces
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _AddNumbers_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _AddNumbers_Response_type_support_ids_t;

static const _AddNumbers_Response_type_support_ids_t _AddNumbers_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _AddNumbers_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _AddNumbers_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _AddNumbers_Response_type_support_symbol_names_t _AddNumbers_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, my_interfaces, srv, AddNumbers_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, my_interfaces, srv, AddNumbers_Response)),
  }
};

typedef struct _AddNumbers_Response_type_support_data_t
{
  void * data[2];
} _AddNumbers_Response_type_support_data_t;

static _AddNumbers_Response_type_support_data_t _AddNumbers_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _AddNumbers_Response_message_typesupport_map = {
  2,
  "my_interfaces",
  &_AddNumbers_Response_message_typesupport_ids.typesupport_identifier[0],
  &_AddNumbers_Response_message_typesupport_symbol_names.symbol_name[0],
  &_AddNumbers_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t AddNumbers_Response_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_AddNumbers_Response_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
  &my_interfaces__srv__AddNumbers_Response__get_type_hash,
  &my_interfaces__srv__AddNumbers_Response__get_type_description,
  &my_interfaces__srv__AddNumbers_Response__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace my_interfaces

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, my_interfaces, srv, AddNumbers_Response)() {
  return &::my_interfaces::srv::rosidl_typesupport_c::AddNumbers_Response_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__struct.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__type_support.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__functions.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
// already included above
// #include "rosidl_typesupport_c/message_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_c/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace my_interfaces
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _AddNumbers_Event_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _AddNumbers_Event_type_support_ids_t;

static const _AddNumbers_Event_type_support_ids_t _AddNumbers_Event_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _AddNumbers_Event_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _AddNumbers_Event_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _AddNumbers_Event_type_support_symbol_names_t _AddNumbers_Event_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, my_interfaces, srv, AddNumbers_Event)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, my_interfaces, srv, AddNumbers_Event)),
  }
};

typedef struct _AddNumbers_Event_type_support_data_t
{
  void * data[2];
} _AddNumbers_Event_type_support_data_t;

static _AddNumbers_Event_type_support_data_t _AddNumbers_Event_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _AddNumbers_Event_message_typesupport_map = {
  2,
  "my_interfaces",
  &_AddNumbers_Event_message_typesupport_ids.typesupport_identifier[0],
  &_AddNumbers_Event_message_typesupport_symbol_names.symbol_name[0],
  &_AddNumbers_Event_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t AddNumbers_Event_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_AddNumbers_Event_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
  &my_interfaces__srv__AddNumbers_Event__get_type_hash,
  &my_interfaces__srv__AddNumbers_Event__get_type_description,
  &my_interfaces__srv__AddNumbers_Event__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace my_interfaces

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, my_interfaces, srv, AddNumbers_Event)() {
  return &::my_interfaces::srv::rosidl_typesupport_c::AddNumbers_Event_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "my_interfaces/srv/detail/add_numbers__type_support.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
#include "rosidl_typesupport_c/service_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
#include "service_msgs/msg/service_event_info.h"
#include "builtin_interfaces/msg/time.h"

namespace my_interfaces
{

namespace srv
{

namespace rosidl_typesupport_c
{
typedef struct _AddNumbers_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _AddNumbers_type_support_ids_t;

static const _AddNumbers_type_support_ids_t _AddNumbers_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _AddNumbers_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _AddNumbers_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _AddNumbers_type_support_symbol_names_t _AddNumbers_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, my_interfaces, srv, AddNumbers)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, my_interfaces, srv, AddNumbers)),
  }
};

typedef struct _AddNumbers_type_support_data_t
{
  void * data[2];
} _AddNumbers_type_support_data_t;

static _AddNumbers_type_support_data_t _AddNumbers_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _AddNumbers_service_typesupport_map = {
  2,
  "my_interfaces",
  &_AddNumbers_service_typesupport_ids.typesupport_identifier[0],
  &_AddNumbers_service_typesupport_symbol_names.symbol_name[0],
  &_AddNumbers_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t AddNumbers_service_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_AddNumbers_service_typesupport_map),
  rosidl_typesupport_c__get_service_typesupport_handle_function,
  &AddNumbers_Request_message_type_support_handle,
  &AddNumbers_Response_message_type_support_handle,
  &AddNumbers_Event_message_type_support_handle,
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_CREATE_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    my_interfaces,
    srv,
    AddNumbers
  ),
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_DESTROY_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    my_interfaces,
    srv,
    AddNumbers
  ),
  &my_interfaces__srv__AddNumbers__get_type_hash,
  &my_interfaces__srv__AddNumbers__get_type_description,
  &my_interfaces__srv__AddNumbers__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace my_interfaces

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_c, my_interfaces, srv, AddNumbers)() {
  return &::my_interfaces::srv::rosidl_typesupport_c::AddNumbers_service_type_support_handle;
}

#ifdef __cplusplus
}
#endif
