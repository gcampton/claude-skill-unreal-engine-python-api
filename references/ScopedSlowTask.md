# `unreal.ScopedSlowTask`

_class_ unreal.ScopedSlowTask( _*args_, _**kwargs_)

Bases: `object`

Type used to create and managed a scoped slow task in Python

__enter__() → self–beginthisslowtask

__exit__( _type_, _value_, _traceback_) → None–endthisslowtask

enter_progress_frame( _work=1.0_, _desc=Text())->None--indicatethatwearetoenteraframethatwilltakeupthespecifiedamountofwork(completesanypreviousframes_)

make_dialog( _can_cancel=False_, _allow_in_pie=False_) → None–createsanewdialogforthisslowtask,ifthereiscurrentlynotoneopen

make_dialog_delayed( _delay_, _can_cancel=False_, _allow_in_pie=False_) → None–createsanewdialogforthisslowtaskafterthegiventimethreshold.Ifthetaskcompletesbeforethistime,nodialogwillbeshown

should_cancel() → bool–Trueiftheuserhasrequestedthattheslowtaskbecanceled
