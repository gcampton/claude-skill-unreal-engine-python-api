# `unreal`

unreal._redirect_warning( _message_, _category_, _filename_, _lineno_, _file=None_, _line=None_)

unreal.find_asset( _name_, _type=Object_, _follow_redirectors=True_) → Object–findanalreadyloadedUnrealassetwiththegivenname,optionallyvalidatingitstype

unreal.find_object( _outer_, _name_, _type=Object_, _follow_redirectors=True_) → Object–findanalreadyloadedUnrealobjectwiththegivenouterandname,optionallyvalidatingitstype

unreal.find_package( _name_) → Package–findanalreadyloadedUnrealpackagewiththegivenname

unreal.flush_generated_type_reinstancing() → None–flushanypendingreinstancingrequestsforPythongeneratedtypes

unreal.generate_class( _type_) → None–generateanUnrealclassforthegivenPythontype

unreal.generate_enum( _type_) → None–generateanUnrealenumforthegivenPythontype

unreal.generate_struct( _type_) → None–generateanUnrealstructforthegivenPythontype

unreal.get_blueprint_generated_types( _...)->tuple(type)/type/None--getthePythontypes(willreturnatupleformultipletypes)forthegivensetofBlueprintassetpaths(maybeasequencetypeorsetofarguments_)

unreal.get_default_object( _type_) → Object–gettheUnrealclassdefaultobject(CDO)ofthegiventype

unreal.get_editor_subsystem() → subsystem–returnstherequestedsubsystemcouldbenull

unreal.get_engine_subsystem() → subsystem–returnstherequestedsubsystemcouldbenull

unreal.get_interpreter_executable_path() → str–getthepathtothePythoninterpreterexecutableofthePythonSDKthispluginwascompiledagainst

unreal.get_type_from_class( _class_) → type–getthebestmatchingPythontypeforthegivenUnrealclass

unreal.get_type_from_enum( _enum_) → type–getthebestmatchingPythontypeforthegivenUnrealenum

unreal.get_type_from_struct( _struct_) → type–getthebestmatchingPythontypeforthegivenUnrealstruct

unreal.is_editor() → Bool–tellsiftheeditorisrunningornot

unreal.load_asset( _name_, _type=Object_, _follow_redirectors=True_) → Object–loadanUnrealassetwiththegivenname,optionallyvalidatingitstype

unreal.load_class( _outer_, _name_, _type=Object_) → Class–loadanUnrealclasswiththegivenouterandname,optionallyvalidatingitsbasetype

unreal.load_module( _str_) → None–loadthegivenUnrealmoduleandgenerateanyPythoncodeforitsreflectedtypes

unreal.load_object( _outer_, _name_, _type=Object_, _follow_redirectors=True_) → Object–loadanUnrealobjectwiththegivenouterandname,optionallyvalidatingitstype

unreal.load_package( _name_) → Package–loadanUnrealpackagewiththegivenname

unreal.LOCTABLE( _id_, _key_) → Text–getalocalizedTextfromthegivenstringtableidandkey

unreal.log( _str_) → None–logthegivenargumentasinformationintheLogPythoncategory

unreal.log_error( _str_) → None–logthegivenargumentasanerrorintheLogPythoncategory

unreal.log_flush() → None–flushthelogtodisk

unreal.log_warning( _str_) → None–logthegivenargumentasawarningintheLogPythoncategory

unreal.new_object( _type_, _outer=Transient_, _name=Default_, _base_type=Object_) → Object–createanUnrealobjectofthegivenclass(andoptionalouterandname),optionallyvalidatingitstype

unreal.NSLOCTEXT( _ns_, _key_, _source_) → Text–createalocalizedTextfromthegivennamespace,key,andsourcestring

unreal.parent_external_window_to_slate( _external_window_, _parent_search_method=SlateParentWindowSearchMethod.ACTIVE_WINDOW_) → None–parentthegivenOSspecificexternalwindowhandletoasuitableSlatewindow

unreal.purge_object_references( _obj_, _include_inners=True_) → None–purgeallreferencestothegivenUnrealobjectfromanylivingPythonobjects

unreal.register_python_shutdown_callback( _callable_) → _DelegateHandle–registerthegivencallable(withnoinputarguments)asacallbacktoexecuteimmediatelybeforePythonshutdown

unreal.register_slate_post_tick_callback( _callable_) → _DelegateHandle–registerthegivencallable(takingasinglefloat)asapre-tickcallbackinSlate

unreal.register_slate_pre_tick_callback( _callable_) → _DelegateHandle–registerthegivencallable(takingasinglefloat)asapre-tickcallbackinSlate

unreal.reload( _str_) → None–reloadthegivenUnrealPythonmodule

unreal.uclass()

decorator used to define UClass types from Python

unreal.uenum()

decorator used to define UEnum types from Python

unreal.ufunction( _meta=None_, _ret=None_, _params=None_, _override=None_, _static=None_, _pure=None_, _getter=None_, _setter=None_)

decorator used to define UFunction fields from Python

unreal.unregister_python_shutdown_callback( _handle_) → None–unregisterthegivenhandlefromapreviouscalltoregister_python_shutdown_callback

unreal.unregister_slate_post_tick_callback( _handle_) → None–unregisterthegivenhandlefromapreviouscalltoregister_slate_post_tick_callback

unreal.unregister_slate_pre_tick_callback( _handle_) → None–unregisterthegivenhandlefromapreviouscalltoregister_slate_pre_tick_callback

unreal.uproperty( _type_, _meta=None_, _getter=None_, _setter=None_)

function used to define UProperty fields from Python

unreal.ustruct()

decorator used to define UStruct types from Python

unreal.uvalue( _val_, _meta=None_)

function used to define constant values from Python
