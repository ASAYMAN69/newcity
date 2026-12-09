
import { TutorList } from '@/components/tutor-list';
import { IndexTemplate } from '@/components/layout/index-template';

export default function TutorsPage() {
  return (
    <IndexTemplate
      container="wide"
      title={<>Find <span className="text-primary">Local Tutors</span></>}
      description="Get personalized help from experienced tutors in your area."
    >
      <TutorList />
    </IndexTemplate>
  );
}
