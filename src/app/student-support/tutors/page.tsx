import { TutorList } from '@/components/tutor-list';

export default function TutorsPage() {
  return (
    <div className="container mx-auto max-w-7xl px-4 py-10 sm:py-12">
      <div className="text-center mb-12">
        <h1 className="text-balance text-4xl font-extrabold tracking-tight md:text-5xl">Find <span className="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">Local Tutors</span></h1>
        <p className="text-muted-foreground mt-4 max-w-2xl mx-auto">
          Get personalized help from experienced tutors in your area.
        </p>
      </div>
      <TutorList />
    </div>
  );
}

    