
import { FurnitureList } from '@/components/furniture-list';
import { IndexTemplate } from '@/components/layout/index-template';

export default function FurniturePage() {
  return (
    <IndexTemplate
      container="wide"
      title={<>Furnish Your <span className="text-primary">New Home</span></>}
      description="Discover stylish and affordable furniture to make your new space feel like home."
    >
      <FurnitureList />
    </IndexTemplate>
  );
}
