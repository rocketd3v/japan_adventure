extends Control

func play_pressed():
	get_tree().change_scene_to_file("res://scenes/game.tscn")
	
func help_pressed():
	get_tree().change_scene_to_file("res://scenes/help.tscn")
	
func settings_pressed():
	get_tree().change_scene_to_file("res://scenes/settings.tscn")
	
func quit_pressed():
	get_tree().quit()
