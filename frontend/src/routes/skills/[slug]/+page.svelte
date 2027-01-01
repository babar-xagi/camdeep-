<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet } from '#lib/api';

	type SkillDetail = {
		name: string;
		icon: string | null;
		description: string;
		learning_outcomes: string[];
		levels: { label: string; description: string; min_score: number; max_score: number }[];
		areas: { name: string; description: string | null }[];
		programs: { slug: string; name: string; target_grade: string }[];
	};

	let skill = $state<SkillDetail | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			skill = await apiGet<SkillDetail>(`/skills/${page.params.slug}`);
		} catch (err) {
			error = err instanceof Error ? err.message : 'Skill not found.';
		}
	});
</script>

<section class="mx-auto max-w-4xl px-4 py-16">
	{#if error}
		<p class="text-red-700">{error}</p>
	{:else if !skill}
		<p>Loading skill...</p>
	{:else}
		<p class="text-5xl">{skill.icon}</p>
		<h1 class="mt-4 text-5xl">{skill.name}</h1>
		<p class="mt-4 text-lg text-navy/75">{skill.description}</p>
		{#if skill.learning_outcomes.length}
			<h2 class="mt-10 text-3xl">Learning outcomes</h2>
			<ul class="mt-4 list-disc space-y-2 pl-5">
				{#each skill.learning_outcomes as outcome}<li>{outcome}</li>{/each}
			</ul>
		{/if}
		{#if skill.areas.length}
			<h2 class="mt-10 text-3xl">Practice areas</h2>
			<div class="mt-4 grid gap-4 md:grid-cols-2">
				{#each skill.areas as area}
					<div class="rounded-2xl border border-navy/10 p-5">
						<p class="font-semibold">{area.name}</p>
						{#if area.description}<p class="mt-2 text-sm text-navy/70">{area.description}</p>{/if}
					</div>
				{/each}
			</div>
		{/if}
		<h2 class="mt-10 text-3xl">Proficiency levels</h2>
		<div class="mt-4 grid gap-4 md:grid-cols-2">
			{#each skill.levels as level}
				<div class="rounded-2xl bg-sand p-5">
					<p class="font-semibold">{level.label}</p>
					<p class="mt-2 text-sm text-navy/70">{level.description}</p>
					<p class="mt-2 text-xs uppercase tracking-wide text-navy/50">{level.min_score}-{level.max_score}</p>
				</div>
			{/each}
		</div>
		{#if skill.programs.length}
			<h2 class="mt-10 text-3xl">Related programs</h2>
			<div class="mt-4 space-y-3">
				{#each skill.programs as program}
					<a href={`/programs/${program.slug}`} class="block rounded-xl border border-navy/10 p-4 font-semibold">
						{program.name} · Grade {program.target_grade}
					</a>
				{/each}
			</div>
		{/if}
	{/if}
</section>
