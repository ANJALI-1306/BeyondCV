class BehaviourFeatures:

    def profile_completeness(self, candidate):

        return candidate.redrob_signals.profile_completeness_score

    def open_to_work(self, candidate):

        return int(
            candidate.redrob_signals.open_to_work_flag
        )

    def profile_views(self, candidate):

        return candidate.redrob_signals.profile_views_received_30d

    def applications_submitted(self, candidate):

        return candidate.redrob_signals.applications_submitted_30d

    def recruiter_response_rate(self, candidate):

        return candidate.redrob_signals.recruiter_response_rate

    def average_response_time(self, candidate):

        return candidate.redrob_signals.avg_response_time_hours

    def connection_count(self, candidate):

        return candidate.redrob_signals.connection_count

    def endorsements_received(self, candidate):

        return candidate.redrob_signals.endorsements_received

    def notice_period(self, candidate):

        return candidate.redrob_signals.notice_period_days

    def github_activity(self, candidate):

        return candidate.redrob_signals.github_activity_score

    def search_appearances(self, candidate):

        return candidate.redrob_signals.search_appearance_30d

    def saved_by_recruiters(self, candidate):

        return candidate.redrob_signals.saved_by_recruiters_30d

    def interview_completion_rate(self, candidate):

        return candidate.redrob_signals.interview_completion_rate

    def offer_acceptance_rate(self, candidate):

        return candidate.redrob_signals.offer_acceptance_rate

    def verified_email(self, candidate):

        return int(
            candidate.redrob_signals.verified_email
        )

    def verified_phone(self, candidate):

        return int(
            candidate.redrob_signals.verified_phone
        )

    def linkedin_connected(self, candidate):

        return int(
            candidate.redrob_signals.linkedin_connected
        )

    def willing_to_relocate(self, candidate):

        return int(
            candidate.redrob_signals.willing_to_relocate
        )

    def generate(self, candidate):

        return {
            "profile_completeness": self.profile_completeness(candidate),
            "open_to_work": self.open_to_work(candidate),
            "profile_views_30d": self.profile_views(candidate),
            "applications_submitted_30d": self.applications_submitted(candidate),
            "recruiter_response_rate": self.recruiter_response_rate(candidate),
            "avg_response_time_hours": self.average_response_time(candidate),
            "connection_count": self.connection_count(candidate),
            "endorsements_received": self.endorsements_received(candidate),
            "notice_period_days": self.notice_period(candidate),
            "github_activity_score": self.github_activity(candidate),
            "search_appearance_30d": self.search_appearances(candidate),
            "saved_by_recruiters_30d": self.saved_by_recruiters(candidate),
            "interview_completion_rate": self.interview_completion_rate(candidate),
            "offer_acceptance_rate": self.offer_acceptance_rate(candidate),
            "verified_email": self.verified_email(candidate),
            "verified_phone": self.verified_phone(candidate),
            "linkedin_connected": self.linkedin_connected(candidate),
            "willing_to_relocate": self.willing_to_relocate(candidate),
        }