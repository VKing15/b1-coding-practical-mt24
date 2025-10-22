class PDController:
    def __init__(self, Kp=0.15, Kd=0.6):
        self.Kp = Kp
        self.Kd = Kd
        self.prev_error = 0.0

    def get_control_action(self, reference, output):
        """
        Compute PD control action: 
        u[t] = Kp * e[t] + Kd * (e[t] - e[t-1])
        where e[t] = reference - output
        """
        error = reference - output
        control_action = self.Kp * error + self.Kd * (error - self.prev_error)
        self.prev_error = error
        return control_action