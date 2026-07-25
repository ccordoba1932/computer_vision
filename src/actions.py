class SmartHomeActions:
    def perform_action(self, name, is_child):
        if name == 'Unknown':
            print('Persona no reconocida: manteniendo estado por seguridad')
            return
        role = 'niño' if is_child else 'adulto'
        print(f'Reconocido: {name} ({role})')
        if is_child:
            self.play_music('kids')
            self.set_lighting('bright')
            self.set_temperature(20)
            self.enable_entertainment_kids()
        else:
            self.play_music('relax')
            self.set_lighting('warm')
            self.set_temperature(22)

    def play_music(self, mood):
        if mood == 'kids':
            print('Activando lista infantil: poniendo música infantil')
        else:
            print('Poniendo música relajante')

    def set_lighting(self, scene):
        print(f'Ajustando iluminación al modo: {scene}')

    def set_temperature(self, degrees):
        print(f'Ajustando temperatura a {degrees}°C')

    def enable_entertainment_kids(self):
        print('Activando funciones de entretenimiento infantil')
