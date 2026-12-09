
import { CateringList } from '@/components/catering-list';
import { IndexTemplate } from '@/components/layout/index-template';

export default function CateringPage() {
  return (
    <IndexTemplate
      container="wide"
      title={<>Find the <span className="text-primary">Perfect Caterer</span></>}
      description="From traditional feasts to modern cuisine, discover the best catering services for your next event."
    >
      <CateringList />
    </IndexTemplate>
  );
}
